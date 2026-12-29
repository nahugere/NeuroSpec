%% Algorithm for identifying Gaussian Peaks

%  Given a flat PSD, this algorithm fits a Gaussian around all peaks that are
%  above the global minimum threshold for power described as input.
%  begins by detecting a global peak, then determines the standard deviation.

%  If the peak of the Gaussian is greater than 0.75 of the s.d, the center
%  frequency, peak power, and width are recorded to a matrix.

function [g, con] = gaussian_peaks_identifier(PSD, min_peak, f)

  con = false;
  g = [0 0 0 0 0];

  % Ensure column vectors
  PSD = PSD(:);
  f = f(:);

  % Find global maximum
  [global_max, max_idx] = max(PSD);

  c_freq = f(max_idx);

  % Check minimum peak height
  if (global_max < min_peak)
    return;
  endif

  half_max = global_max / 2;

  %% Find left half-height boundary

  left_idx = max_idx;

  while (left_idx > 1 && PSD(left_idx-1) >= half_max)
    left_idx--;
  endwhile

  % Reject if the peak reaches the left frequency boundary
  if (left_idx == 1)
    return;
  endif

  % Interpolate the left crossing
  x1 = f(left_idx-1);
  x2 = f(left_idx);

  y1 = PSD(left_idx-1);
  y2 = PSD(left_idx);

  f_left = x1 + (half_max-y1)*(x2-x1)/(y2-y1);

  %% Find right half-height boundary

  right_idx = max_idx;

  while (right_idx < length(PSD) && PSD(right_idx+1) >= half_max)
    right_idx++;
  endwhile

  % Reject if the peak reaches the right frequency boundary
  if (right_idx == length(PSD))
    return;
  endif

  % Interpolate the right crossing
  x1 = f(right_idx);
  x2 = f(right_idx+1);

  y1 = PSD(right_idx);
  y2 = PSD(right_idx+1);

  f_right = x1 + (half_max-y1)*(x2-x1)/(y2-y1);

  %% Estimate standard deviation

  left_width = c_freq - f_left;
  right_width = f_right - c_freq;

  % Use the shorter side
  width = min(left_width, right_width);

  sd = width / sqrt(2 * log10(2));

  %% Return parameters

  g = [global_max, c_freq, sd, f_left, f_right];

  con = true;

endfunction
