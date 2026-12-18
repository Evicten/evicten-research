/* Cloud controller (from AriTube): keeps personal state in sync with a backend.
   It doesn't know about Firebase: firebase-backend.js passes in an
   object `B` with the calls listed below, so the same code can run against a fake
   backend in tests.

   B.onAuth(cb)                 cb(user|null) whenever sign-in changes; user = {uid, name, email, photo}
   B.signIn() / B.signOut()
   B.getUserState(uid)          -> state object or null
   B.setUserState(uid, state)   replaces the whole state
   B.updateUserState(uid, ops)  ops from SyncCore.diff
*/
(() => {
'use strict';
const SYNC_KEY = 'vi:synced';
const FLUSH_EVERY = 30000;   // at most one write every 30 s while watching
const REFRESH_AFTER = 60000; // fetch again when the tab comes back after a minute

window.CloudInit = function (B) {
  const A = window.App, C = window.SyncCore;
  let user = null, flushTimer = null, lastPull = 0;
  let queue = Promise.resolve();
  const getSynced = () => { try { return JSON.parse(localStorage.getItem(SYNC_KEY) || 'null'); } catch (e) { return null; } };
  const setSynced = v => { try { v ? localStorage.setItem(SYNC_KEY, JSON.stringify(v)) : localStorage.removeItem(SYNC_KEY); } catch (e) {} };
  // run cloud jobs one at a time, so a pull and a flush never overlap
  const serial = fn => (queue = queue.then(fn).then(() => A.setSyncStatus(user ? 'ok' : 'off'), err => { console.warn('sync:', err); A.setSyncStatus('error'); }));

  // Fetch the cloud copy and combine it with this browser's copy.
  async function pull() {
    if (!user) return;
    const uid = user.uid;
    const before = C.pick(A.getState());
    const remote = await B.getUserState(uid);
    const synced = getSynced();
    let merged;
    if (remote && synced && synced.uid === uid) {
      // This browser was in sync before: replay only what changed here since then.
      const ops = C.diff(before, synced.base);
      merged = C.apply(remote, ops);
      if (ops.length) await B.updateUserState(uid, ops);
    } else {
      // First sign-in on this browser (or a new account): keep everything from both sides.
      merged = C.union(before, remote || {});
      await B.setUserState(uid, merged);
    }
    if (!user || user.uid !== uid) return;
    // Keep changes made while we were waiting (e.g. progress ticks during playback).
    const during = C.diff(C.pick(A.getState()), before);
    setSynced({ uid, base: merged });
    lastPull = Date.now();
    A.replaceState(C.apply(merged, during));
    if (during.length) scheduleFlush();
  }

  // Send local changes to the cloud.
  async function flush() {
    clearTimeout(flushTimer); flushTimer = null;
    if (!user) return;
    const synced = getSynced();
    if (!synced || synced.uid !== user.uid) return;
    const now = C.pick(A.getState());
    const ops = C.diff(now, synced.base);
    if (!ops.length) return;
    try { await B.updateUserState(user.uid, ops); }
    catch (e) { if (e && e.code === 'not-found') await B.setUserState(user.uid, now); else throw e; }
    setSynced({ uid: user.uid, base: now });
  }
  function scheduleFlush() { if (user && !flushTimer) flushTimer = setTimeout(() => serial(flush), FLUSH_EVERY); }


  B.onAuth(async u => {
    const prev = user;
    user = u;
    if (!u) { A.setUser(null, false); if (prev) setSynced(null); return; }
    A.setUser(u, false);
    A.setSyncStatus('syncing');
    serial(pull);
  });

  document.addEventListener('visibilitychange', () => {
    if (!user) return;
    if (document.hidden) serial(flush);
    else if (Date.now() - lastPull > REFRESH_AFTER) { serial(flush); serial(pull); }
  });
  addEventListener('pagehide', () => { if (user) flush().catch(() => {}); });


  window.Cloud = {
    available: true,
    dirty: scheduleFlush,
    signIn: () => B.signIn().catch(e => { if (e && e.code !== 'auth/popup-closed-by-user' && e.code !== 'auth/cancelled-popup-request') A.toast('Sign-in failed: ' + (e.message || e)); }),
    async signOut() {
      await serial(flush);
      await B.signOut();
      setSynced(null);
      A.resetState(); // the cloud has everything; start this browser clean
    },
    syncNow: () => serial(async () => { await flush(); await pull(); }),
  };
  A.cloudReady();
};
})();
