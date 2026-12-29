function neurospec(f, y, max_p, min_v)
  y_original = y
  pct = 2.5

  % In the log plane, it becomes linear and linear regression can be applied
  % to estimate the offset and the slope.

  % First-pass estimate
  params = polyfit(log10(f), y, 1);
  apc    = params(2) + (params(1)*log10(f));

  %% Remove aperiodic fit
  y = y - apc;

  subplot(1,2,1)
  hold on;
  plot(f, y); plot(f, apc);

  %% Extracting peaks
  peaks = zeros(0, 5);

  % Identify peaks
  for i = 1:max_p

    % Identify peak parameters
    [g_param, con] = gaussian_peaks_identifier(y, min_v, f);

    % Store peaks
    peaks(i,:) = g_param;

    if (!con)
      break
    endif

    % Fit the peak
    g_dist = generate_periodic(g_param(1), g_param(2), g_param(3), f);

    % remove peak
    y = y - g_dist;

  endfor

  %% Add the estimated aperiodic back
  y = y + apc;
  plot(f, y);

  %% Construct the fit
  fitpar = polyfit(log10(f), y, 1);
  fitted = fitpar(2) + (fitpar(1)*log10(f));

  for i = 1:size(peaks)(1)
    % Generate Gaussian Peak
    g = generate_periodic(peaks(i, 1),peaks(i, 2),peaks(i, 3),f);

    % Add to the fit
    fitted = fitted + g;

  endfor


  %% Calculate effectiveness
  R  = corr(y_original, fitted);
  R2 = R.^2;

  MAE = mean(abs(y_original - fitted));

  display(R2);
  display(MAE);

  subplot(1,2,2)
  plot(f, fitted); hold on
  plot(f, y_original)
endfunction
