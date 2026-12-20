# Counterplay

[Play Acting](https://yuanrui3.github.io/counterplay/#court) · [Play Football](https://yuanrui3.github.io/counterplay/#football) · [Watch the 97-second tutorial](https://yuanrui3.github.io/counterplay/tutorial.html)

**Planes checkpoint** builds on [Impulse](https://github.com/yuanrui3/counterplay/tree/codex/impulse-checkpoint) with revised LHM++ faces for both games. It adjusts the eyes, nose, cheeks, jaw and lip corners, adds individual brow hairs and changes skin and hair shading. The football player also has better coverage inside the mouth during wide turns.

This is an experimental build. In three reference views per character, the estimated mouth widths were closer to the footage, while eyelid opening was less accurate. These measurements depend on expression, lighting and camera angle. The game keeps Impulse's movement, reaction timing and controls. Press **I** in Hybrid mode to compare soft tissue on and off.

This branch is a playable checkpoint. [Download the checkpoint HTML](https://raw.githubusercontent.com/yuanrui3/counterplay/codex/planes-checkpoint/index.html) and open the saved file locally. The play links above open the main release. The first download is about 79 MB.

For a close-up, choose **Acting → View → Face** or **Football → 3D orbit → Face**. Press **E** or select **Reactions** (the eye icon on small screens) to cycle between Natural, Expressive and Original. Press **H** or use the model button to switch between Hybrid and Studio at the same pose. The tutorial shows the earlier Ensemble release. The gameplay controls still apply.

![Counterplay tutorial cover](poster.jpg)

## Acting

You direct Arthur Kirkland during a courtroom speech. Finish with **65 jury attention** or more.

1. Choose **Start speech**. Aim at the jury and keep heat in the green band between 32 and 72. Use **2** to ease off and **3** to emphasize a point.
2. At each of three pauses, read the effects and select a card or press **1–3**. Take your time. The clock waits for your decision.
3. Try **4** for laughter from the jury, **5** for Fleming or **6** for the judge. Change the tone and try the same interruption again. These nine possible replies use fictional dialogue and a synthetic imitation of Al Pacino's voice.
4. Wait for the reply to finish or use **Return to speech** or **Esc**. If you started while paused, select **Resume speech**. **Z** undoes the last action.

## Football

Choose **Play challenge** and then **Start run**. Watch the white marker and tap the action once when it enters the green band. Press **2** to pass, **5** to cut inside and **6** to shoot. Try a different moment with **Retry**, then use **Compare** to see how the attack changes without your call.

## Run or edit the game

The Planes player in `index.html` includes the JavaScript source, styles, WebAssembly renderer, 3D assets and game audio. Download the HTML file and open it locally to play offline. Keep the tutorial files next to it to watch the optional lesson. Serve the folder over HTTP for browser captions.

To work on smaller files, run these commands in the repository root with Python 3.

```sh
python3 edit.py check
python3 edit.py split
# Edit the files under edit/
python3 edit.py build
```

The build repacks the edited layout and ten scripts into `index.html`. The generated edit folder stays out of Git. Commit the rebuilt HTML. GitHub Pages serves the repository root on the default branch. The tutorial can be replaced without rebuilding either game.

## Credits and media

The portrait changes draw on [Seung Hyuck Kang’s anatomical studies](https://gamesartist.co.uk/mbappe/) and [Jay Howse’s approach to sculpting and hair](https://jay_howse.artstation.com/projects/0nd01e). Both artists’ models and textures remain separate from this project.

The two leads use [Local 3D Studio](https://github.com/yuanrui3/local-3d-studio) reconstructions with editable facial control meshes. The football face uses measurements from match footage and a [Vanity Fair interview](https://www.vanityfair.com/video/watch/vf-bespoke-kylian-mbappe-cover-video). The interview video and audio are excluded from the game.

This is an independent interactive study. The courtroom contains a film excerpt with original audio from *…And Justice for All* (1979), source-derived imagery and separately labeled synthetic lines. The football game depicts Kylian Mbappé and uses match and training references, including crowd and boot sounds. The tutorial distinguishes film audio from fictional AI replies.

No endorsement by the players, performers or rights holders is implied. Third-party media and likenesses remain subject to their respective rights. No blanket reuse license is offered. The embedded Inter, IBM Plex Mono and Source Serif 4 fonts retain their license notices in the HTML.
