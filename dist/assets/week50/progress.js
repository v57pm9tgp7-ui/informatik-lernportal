// Keep previously completed work and reopen returning learners near their last step.
(() => {
  const stages = {P1:[0,1,2,5], P2:[0,1,3], P3:[0,3,5,7,9,12], P4:[0,1,4],
    P5:[0,1,3], P6:[3,3,4], P7:[0,2,3,4], W1:[0,2,3], W2:[0,2,3]};
  const checks = {P1:[[0,0]], P2:[], P3:[], P4:[[2,1]], P5:[], P6:[],
    P7:[], W1:[], W2:[[0,0]]};
  function current(raw) {
    if(!raw || !raw.tasks || typeof raw.tasks!=='object') return {tasks:{}};
    const result={...raw,tasks:{...raw.tasks}};
    for(const [id,old] of Object.entries(result.tasks)) {
      if(!old || old.revision===2 || !stages[id]) continue;
      const prior=Array.isArray(old.checks)?old.checks:[];
      const done=old.done===true;
      const remapped=[];
      for(const [from,to] of checks[id]) if(prior[from]) remapped[to]=true;
      const block=stages[id][old.block] ?? 0;
      result.tasks[id]={...old,revision:2,block,checks:remapped,done,
        previousChecks:{done,block:old.block||0,checks:prior}};
    }
    return result;
  }
  function label(s) {
    if(s?.done) return s.previousChecks?.done && !s.rechecked ? 'Früher geprüft' : 'Geprüft';
    return s?.started ? 'Begonnen' : 'Offen';
  }
  // The saved reading position is independent of a learner confirming a step.
  function completed(state,total) {
    const entries=Array.isArray(state?.completedSteps) ? state.completedSteps : [];
    return new Set(entries.filter(n=>Number.isInteger(n) && n>=0 && n<total));
  }
  function after(finished,total,index) {
    for(let n=index+1;n<total;n++) if(!finished.has(n)) return n;
    for(let n=0;n<index;n++) if(!finished.has(n)) return n;
    return total; // The self-check follows the last outstanding step.
  }
  function resume(state,total) {
    const saved=Number.isInteger(state?.block) ? Math.min(total,Math.max(0,state.block)) : 0;
    const finished=completed(state,total);
    if(!state?.done && finished.has(saved)) return after(finished,total,saved);
    return saved;
  }
  function stepCount(state,total) {
    if(state?.done && !Array.isArray(state.completedSteps)) return 'Einzelschritte bisher nicht erfasst';
    return completed(state,total).size+' von '+total+' Schritten abgehakt';
  }
  window.Word50Progress={current,label,completed,after,resume,stepCount};
})();
