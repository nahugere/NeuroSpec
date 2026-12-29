%% Generate Periodic Component
%  The

function opc = generate_periodic(a, c, w, f)

  % a = amplitude, power of the peak
  % c = center frequency
  % w = width

  opc = a * exp( -(f - c).^2/(2 * (w.^2)));

endfunction
