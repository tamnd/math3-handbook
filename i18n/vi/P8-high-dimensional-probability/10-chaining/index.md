---
title: "Phương pháp xâu chuỗi và bất đẳng thức Dudley"
source: content/P8-high-dimensional-probability/10-chaining/index.md
source_hash: "06e4dec2"
translator: agent
reviewed_by: ""
---

Với $N$ giá trị của một chuyển động Brown trên một lưới của $[0, 1]$, cận hợp tăng theo $N$, mặc dù tất cả các giá trị này thuộc cùng một quỹ đạo liên tục có giá trị lớn nhất hữu hạn. @fig:chn-opening cho thấy khoảng cách giữa cận này và kỳ vọng thật.

::: figure fig:chn-opening {fig=p8-chn-opening width=1.0 panels=2}
(a) Một quỹ đạo của chuyển động Brown trên $[0, 1]$ và giá trị lớn nhất của quỹ đạo (chấm). (b) Kỳ vọng của giá trị lớn nhất trên lưới $\frac1N, \frac2N, \ldots, 1$ (các chấm), giới hạn $\sqrt{2/\pi}$ của kỳ vọng này (nét đứt), và cận $\sqrt{2 \log N}$ của Mục 1.8 (nét liền). Trục của $N$ có thang lôgarit.
:::

Cận hợp không dùng đến việc các giá trị cạnh nhau gần như bằng nhau. Trong phương pháp xâu chuỗi, mỗi điểm được nối với một điểm của một lưới thô bằng một chuỗi gồm các bước ngắn, đi qua các lưới ngày càng mịn. Kết quả là một cận cho cận trên đúng của một quá trình, tính theo các số phủ của tập chỉ số.

## Mục tiêu

Sau chương này bạn có thể:

- tìm một khoảng cách và một bản sửa đổi cho một quá trình có gia số dưới Gauss;
- chặn kỳ vọng và đuôi của một cận trên đúng bằng tích phân entropy;
- chứng tỏ rằng một quá trình có các quỹ đạo liên tục, và chặn dao động của các quỹ đạo đó;
- chặn sai số của một mẫu cho mọi hàm Lipschitz cùng một lúc, và cho một lớp VC mà không có lôgarit;
- chứng tỏ bằng một ví dụ rằng tích phân entropy có thể quá lớn;
- tính tổng entropy của một tập hữu hạn các điểm.

## Kiến thức cần có

Chương 1: @thm:sgv-equivalence, @prop:sgv-sum, @prop:sgv-maximum, @prop:sgv-gaussian-maximum. Chương 6: @def:rmn-covering, @prop:rmn-packing, @prop:rmn-volume. Chương 8: @def:gcp-canonical-metric, @thm:gcp-sudakov, @lem:gcp-maurey. Chương 9: @thm:vcu-symmetrization, @thm:vcu-covering. P1: @lem:lln-hoeffding-lemma, @thm:borel-cantelli-first. P3: @def:brown-brownian, @prop:brown-maximum. N3: @thm:cmpl-extension. N6: @thm:mct-monotone, @prop:lsp-riesz-subsequence.

Trong chương này, $T$ là một tập chỉ số khác rỗng có một khoảng cách $d$, và $\Delta(T)$ là đường kính của $T$. Như trong Chương 8, ta cho phép $d(s, t) = 0$ với hai điểm khác nhau. Ký hiệu $N(T, d, \varepsilon)$ chỉ một số phủ, còn $N$ không có ngoặc là cỡ của một mẫu hoặc số điểm của một lưới. Chỉ trong một tích phân theo $\varepsilon$, ta viết $\sqrt{\log N}$ thay cho $\sqrt{\log N(T, d, \varepsilon)}$. Hàm $\sqrt{\log N(T, d, \varepsilon)}$ bằng $\infty$ nếu số phủ bằng $\infty$. Các chữ $C$ và $c$ chỉ các hằng số tuyệt đối dương.

Các chương trình nằm trong `examples/P8/chaining/`.
