%% Algorithm for identifying Gaussian Peaks

%  Given a flat PSD, this algorithm fits a Gaussian around all peaks that are
%  above the global minimum threshold for power described as input.
%  begins by detecting a global peak, then determines the standard deviation.

%  If the peak of the Gaussian is greater than 0.75 of the s.d, the center
%  frequency, peak power, and width are recorded to a matrix.

function [g, con] = gaussian_peaks_identifier(PSD, min_peak, f)

  % Detect global maximum
  global_max = max(PSD);
  max_idx    = find(PSD == global_max);
  half_max   = global_max / 2;
  c_freq     = f(max_idx);
  con        = true;

  if (global_max <= min_peak)
    con = false
    g   = 0
    return
  endif

  % Detect the freq for half max on the left side

  %%%%% !!!!! Remove one sided peaks

  f1 = 1;
  for i = max_idx-1:-1:1
    if (PSD(i) >= half_max)
      f1 = i;
    else
      break
    endif
  endfor

  % Detect the freq for half max on the right side
  f2 = 1;
  for i = max_idx+1:1:length(PSD)
    if (PSD(i) >= half_max)
      f2 = i;
    else
      break
    endif
  endfor

  width = sqrt( (f(f2) - f(f1)) / sqrt( 2 * log(2)) );

  g = [global_max c_freq width f(f1) f(f2)];

endfunction
