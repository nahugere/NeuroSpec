rng(0);

%% Generating PSD

f = (1:0.5:40)'; % 1-40 Hz

min_v = 0.3;

true_b = 2.0; true_chi = 1.5;
y = true_b - true_chi * log10(f); % aperiodic component
y = y + 0.8 * exp(-(f - 10).^2 / (2 * 1.5^2)); % alpha-like peak
y = y + 0.4 * exp(-(f - 22).^2 / (2 * 2.0^2)); % beta-like peak
y = y + 0.02 * randn(size(f));

plot(f, y);

%% Estimating aperiodic fit
apc = generate_aperiodic(2.7, 1.8, .82, f);

%% Remove aperiodic fit
y = y - apc;

hold on; plot(f, y); plot(f, apc);

%% Extracting peaks

% ====================================
%!! Not efficient for frequent peaks.
% ====================================

peaks  = [];
freqs  = [];
wdths  = [];
detect = false;

for i=2:length(y)
  if ( y(i) < y(i-1) && detect && y(i) > min_v)

    % ==============================================================
    %!! Better detection algorithm to detect frequent peaks and FWHM
    % ==============================================================

    for j = 1:i
      if (y(i)/2 == round(y(j)))
        wdths(i) = y(i)/2;
      endif
    endfor

    peaks(i) = y(i);
    freqs(i) = f(i);
    detect   = false;
  elseif (y(i) < y(i-1))
    detect = true;
  endif
endfor
