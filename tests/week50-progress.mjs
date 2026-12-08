import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import {strict as assert} from 'node:assert';
import {test} from 'node:test';

const scope = {window: {}};
runInNewContext(readFileSync(new URL('../dist/assets/week50/progress.js', import.meta.url), 'utf8'), scope);
const progress = scope.window.Word50Progress;

test('Visiting a step or returning from an older version never confirms it', () => {
  const {tasks} = progress.current({tasks: {P5: {started: true, done: true, block: 1, checks: [true]}}});
  assert.equal(progress.label(tasks.P5), 'Früher geprüft');
  assert.equal(progress.resume(tasks.P5, 3), 1);
  assert.equal(progress.completed(tasks.P5, 3).size, 0);
  assert.equal(progress.stepCount(tasks.P5, 3), 'Einzelschritte bisher nicht erfasst');
  assert.equal(progress.stepCount({block: 2}, 3), '0 von 3 Schritten abgehakt');
});

test('Only explicitly confirmed in-range steps count, including after reload', () => {
  const state = JSON.parse(JSON.stringify({started: true, revision: 2, block: 1, completedSteps: [0, 0, 2, 5, -1, '1']}));
  const refreshed = progress.current({tasks: {P5: state}}).tasks.P5;
  assert.deepEqual([...progress.completed(refreshed, 3)], [0, 2]);
  assert.equal(progress.stepCount(refreshed, 3), '2 von 3 Schritten abgehakt');
  assert.equal(progress.resume(refreshed, 3), 1);
});

test('The next destination stays in the task and wraps to an earlier unfinished step', () => {
  assert.equal(progress.after(new Set([0]), 3, 0), 1);
  assert.equal(progress.after(new Set([0, 2]), 3, 2), 1);
  assert.equal(progress.after(new Set([0, 1, 2]), 3, 2), 3);
  assert.equal(progress.after(new Set([1, 2]), 3, 3), 0);
  assert.equal(progress.resume({block: 0, completedSteps: [0, 2]}, 3), 1);
  assert.equal(progress.resume({block: 3, completedSteps: [0, 1, 2]}, 3), 3);
});
