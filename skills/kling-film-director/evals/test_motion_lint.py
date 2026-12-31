from pathlib import Path
import runpy
import unittest

lint = runpy.run_path(str(Path(__file__).resolve().parents[1]/'scripts/lint_director_prompt.py'))['lint_prompt']
def check(cue, dur=45, model='kling-video-v4_5_preview'):
    text = """[INTENT] Sweep
[LOGIC] PERFORMANCE LOGIC: ink. EDITING LOGIC: continuous. AUDIO MASTERING: dry
[AESTHETIC] paper
[OPENING] still
[EXECUTION]
0-5s [CAM] static -> [ACT] ink travels -> [AUDIO/VFX/ENV/TRANS] """ + cue
    return lint(text.replace('0-5s',f'0-{dur}s'), dur, 'multi_slot', [], model=model)

class Checks(unittest.TestCase):
    def test_visual(self):
        for cue in ['NO DIALOGUE.', 'Without spoken dialogue. Waves.', 'Title: “白昼”', '字幕：「月光」', 'On-screen text: "Morning"', '[SILENCE]', 'Dialogue: none', 'rain']:
            with self.subTest(cue=cue):
                r=check(cue)
                self.assertTrue(r['ok'],r)
                self.assertFalse(r['warnings'],r)
                self.assertEqual(r['shot_count'],1)
    def test_spoken(self):
        for cue in ['Dialogue: hello','DIALOGUE: 「走」','Title: “标题” Dialogue: "Go"','She says "Go"', '无对白。对白：走。']:
            with self.subTest(cue=cue):
                e=str(check(cue)['errors'])
                self.assertIn('MISSING_LANGUAGE_LOCK',e)
                self.assertIn('MISSING_VOICE_LOCK',e)
    def test_other_checks(self):
        self.assertIn('MODEL_DURATION_EXCEEDED',str(check('ink',46)['errors']))
        self.assertIn('OMNI_SHOT_BUDGET',str(check('ink',20,'kling-video-v4_0')['warnings']))
        self.assertIn('TTS_TAG_LEAK',str(check('[cough]')['errors']))
        self.assertIn('DIALOGUE_OVER_BUDGET',str(check('Dialogue: “这是一段故意写得非常长的对白用来测试时长”',3)['warnings']))
        self.assertFalse(check('Title: “这是一段故意写得非常长的标题用来测试时长”',3)['warnings'])
if __name__ == '__main__':
    unittest.main()
