const stage = document.querySelector('[data-model-stage]');
if (stage) {
  const open = stage.querySelector('[data-load]');
  const controls = stage.querySelector('[data-controls]');
  const feedback = stage.querySelector('[data-feedback]');
  const still = stage.querySelector('.poster');
  const label = stage.querySelector('[data-stage-label]');
  const field = stage.querySelector('.inspection-field');
  const orbit = ['FPHacker', 'FPLotus'].includes(stage.dataset.id) ? '22deg 61deg auto' : '-57deg 63deg auto';
  let viewer;

  open.hidden = false;
  open.addEventListener('click', async () => {
    open.disabled = true;
    open.textContent = 'Loading model…';
    feedback.hidden = true;
    try {
      await import('./vendor/model-viewer-4.1.0/model-viewer.min.js');
      viewer = document.createElement('model-viewer');
      viewer.setAttribute('alt', still.alt + ' with its posed hands. Drag or use arrow keys to rotate.');
      viewer.setAttribute('camera-controls', '');
      viewer.tabIndex = -1;
      // Native keyboard orbit lives on the viewer's focusable shadow surface.
      viewer.addEventListener('focus', () => {
        if (!viewer.shadowRoot.activeElement) {
          viewer.shadowRoot.querySelector('[tabindex="0"]')?.focus();
        }
      });
      viewer.setAttribute('disable-pan', '');
      viewer.setAttribute('interaction-prompt', 'none');
      viewer.setAttribute('touch-action', 'pan-y');
      viewer.setAttribute('loading', 'eager');
      viewer.setAttribute('environment-image', 'neutral');
      viewer.setAttribute('camera-orbit', orbit);
      viewer.dataset.loading = '';
      await new Promise((resolve, reject) => {
        viewer.addEventListener('load', resolve, { once: true });
        viewer.addEventListener('error', reject, { once: true });
        viewer.src = stage.dataset.model;
        field.append(viewer);
      });
      delete viewer.dataset.loading;
      still.hidden = true;
      open.hidden = true;
      controls.hidden = false;
      label.textContent = 'Interactive model';
      feedback.textContent = 'Drag or use arrow keys to orbit. Scroll or pinch to zoom.';
      feedback.hidden = false;
      viewer.focus();
    } catch {
      viewer?.remove();
      open.textContent = 'Retry 3D viewer';
      open.disabled = false;
      feedback.textContent = '3D view unavailable. See the model preview or download the GLB below.';
      feedback.hidden = false;
    }
  });
  for (const button of controls.querySelectorAll('[data-zoom]')) {
    button.addEventListener('click', () => viewer.zoom(button.dataset.zoom === 'in' ? 2 : -2));
  }
  controls.querySelector('[data-reset]').addEventListener('click', () => {
    viewer.cameraOrbit = orbit;
    viewer.fieldOfView = 'auto';
    viewer.jumpCameraToGoal();
  });
}
