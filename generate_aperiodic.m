%% Generate Aperiodic Component
%  The component exhibits a pink-noise like curve

function apc = generate_aperiodic(b, k, x, f)

  % b   = offset, which is the vertical position of the aperiodic component
  % k   = knee, controls the curvature of the aperiodic component
  % x   = exponent, the speed for which power decreases

  apc = b - log(k + f.^x);

endfunction
