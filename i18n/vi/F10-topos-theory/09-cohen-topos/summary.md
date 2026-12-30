---
title: "Tóm tắt"
source: content/F10-topos-theory/09-cohen-topos/summary.md
source_hash: "d2fe78d7"
translator: agent
reviewed_by: ""
---

- Một điều kiện là một hàm bộ phận hữu hạn, và một điều kiện cưỡng bức một mệnh đề khi mỗi mở rộng của nó giữ mệnh đề đó. Các điều kiện quyết định một mệnh đề tạo thành một tập trù mật (@fig:cotp-opening).
- Giả thuyết continuum trong một topos, $\mathsf{ICH}$, nói rằng mỗi $X \colon PPN$ là đếm được hoặc $X \times N$ có một ánh xạ lên $PN$ (@def:cotp-ch). Trong $\mathsf{Set}$ có tiên đề chọn, nó là giả thuyết thông thường (@prop:cotp-ch-sets).
- Topos Cohen là topos các bó đối với tôpô trù mật trên các hàm bộ phận hữu hạn từ $B \times \mathbb{N}$ vào $2$ (@def:cotp-cohen-topos). Nó là Boole, và quan hệ cưỡng bức được tính bằng các mở rộng và tính trù mật (@prop:cotp-truth).
- Các bó hằng là các lớp của các hàm hằng địa phương trên các sàng trù mật (@prop:cotp-constant). Các câu về các tập cũ giữ chân lý của chúng trong $\mathsf{Set}$ (@cor:cotp-constants).
- Vật con generic cho một đơn cấu $g \colon \hat{B} \to P\hat{\mathbb{N}}$ có các giá trị khác mỗi tập con cũ của $\mathbb{N}$ (@thm:cotp-generic).
- Các phản xích các điều kiện là đếm được (@lem:cotp-ccc). Vậy một điều kiện cưỡng bức nhiều nhất $\lvert S \rvert \cdot \aleph_0$ giá trị của một ánh xạ bộ phận từ $\hat{S}$ (@thm:cotp-no-epi).
- Với $\lvert B \rvert > 2^{\aleph_0}$, topos Cohen làm cho $\neg \mathsf{ICH}$ hằng đúng (@thm:cotp-ch-fails). Trong các bó trên một tập sắp thứ tự bộ phận bất kỳ đối với tôpô trù mật, mỗi toàn cấu có một nghịch đảo phải (@thm:cotp-choice).
- Topos làm sụp dùng các hàm bộ phận đếm được từ $\omega_1$ vào $\mathcal{P}(\mathbb{N})$ (@def:cotp-collapse). Nó không có tập con mới nào của $\mathbb{N}$ (@lem:cotp-closed), và $\mathsf{ICH}$ đúng trong nó (@thm:cotp-ch-holds).
- Thương của một topos theo một bộ lọc của $\operatorname{Sub}(1)$ là một topos, và hàm tử thương là hàm tử logic (@thm:cotp-filterquotient). Với một siêu lọc và một topos có tiên đề chọn và có vật số tự nhiên, thương đó là một mô hình của ETCS (@thm:cotp-well-pointed).
- Các phần logic nhỏ và các thương của topos theo bộ lọc cho hai mô hình của ETCS, một mô hình có $\mathsf{ICH}$ và một mô hình có phủ định của nó (@cor:cotp-independence). Đây là tính độc lập với ETCS, không phải với ZFC.
- Gói `examples/F10/conditions` lưu các điều kiện dưới dạng các mặt nạ bit. Nó kiểm tra tính tương thích và tính trù mật, và nó đếm các phản xích và các mở rộng của chúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{Sv}(R)$ | công thức nói rằng $R$ là đơn trị | @sec:cotp-statement |
| $\mathrm{C}(X)$ | công thức “$X$ là đếm được”; $\mathrm{D}(X)$ nói rằng $X \times N$ có một ánh xạ lên $PN$ | @sec:cotp-statement |
| $\mathsf{ICH}$ | giả thuyết continuum trong một topos | @sec:cotp-statement |
| $\mathsf{Sh}_{\neg\neg}(P)$ | các bó trên một tập sắp thứ tự bộ phận $P$ đối với tôpô trù mật | @sec:cotp-topos |
| $\operatorname{Fn}(B \times \mathbb{N}, 2)$ | các hàm có ít hơn $\omega$ phần tử từ một phần của $B \times \mathbb{N}$ vào $2$ | @sec:cotp-topos |
| $\hat{S}$, $\hat{s}$ | bó hằng $L(S)$ và phần tử toàn cục của nó tại $s \in S$ | @sec:cotp-topos |
| $\operatorname{Fn}(\omega_1, \mathcal{P}(\mathbb{N}), \omega_1)$ | các hàm có ít hơn $\omega_1$ phần tử từ một phần của $\omega_1$ vào $\mathcal{P}(\mathbb{N})$ | @sec:cotp-collapse |
| $\mathcal{E}_{\mathcal{F}}$ | thương của $\mathcal{E}$ theo một bộ lọc $\mathcal{F}$ | @sec:cotp-filterquotient |
| $[U, f]$ | lớp của một ánh xạ $f \colon U \times X \to Y$ trong $\mathcal{E}_{\mathcal{F}}$ | @sec:cotp-filterquotient |
| $\sigma_{\mathsf{ICH}}$ | câu bậc nhất về một mô hình của ETCS, là cách đọc của $\mathsf{ICH}$ trong mô hình đó | @sec:cotp-independence |
