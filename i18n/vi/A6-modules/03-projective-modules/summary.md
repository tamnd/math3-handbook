---
title: Tóm tắt
source: content/A6-modules/03-projective-modules/summary.md
source_hash: "836a9079"
translator: agent
reviewed_by: ""
---

- Ánh xạ đi ra từ một môđun tự do nâng được qua mọi toàn ánh (@lem:proj-free-lift), và mọi môđun đều là thương của một môđun tự do, với một trình bày $R^{(I)} \to R^{(J)} \to M \to 0$ (@eq:proj-presentation).
- Một môđun là xạ ảnh khi các ánh xạ đi ra từ nó nâng được qua các toàn ánh (@def:proj-projective). Điều này xảy ra khi và chỉ khi mọi toàn ánh tới nó đều chẻ ra, khi và chỉ khi nó là một hạng tử trực tiếp của một môđun tự do, và khi và chỉ khi nó là ảnh của một tự đồng cấu lũy đẳng của một môđun tự do (@thm:proj-equivalent). Tổng trực tiếp và hạng tử trực tiếp của các môđun xạ ảnh là xạ ảnh (@prop:proj-direct-sum), còn môđun con và thương thì không nhất thiết (@pit:proj-sub-quotient).
- Một phần tử lũy đẳng $e$ của $R$ cho $R = Re \oplus R(1 - e)$ (@eq:proj-ring-split). Vì vậy $\mathbb{Z}/2$ và $\mathbb{Z}/3$ là xạ ảnh và không tự do trên $\mathbb{Z}/6$ (@prop:proj-crt-summands), và không gian cột $k^n$ là xạ ảnh và không tự do trên $M_n(k)$ (@prop:proj-columns). Trên một miền iđêan chính, mọi môđun xạ ảnh hữu hạn sinh đều tự do (@thm:proj-pid-free).
- Iđêan $I = (2, 1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ là xạ ảnh và không tự do, và $I \oplus I \cong R^2$ qua một ma trận lũy đẳng tường minh cỡ $2 \times 2$ (@thm:proj-ideal-not-free, @eq:proj-ideal-idempotent). Định lý Steinitz mô tả mọi môđun như vậy trên vành các số nguyên của một trường số (@thm:proj-steinitz).
- Các môđun xạ ảnh hữu hạn sinh chính là các môđun $R^n e$ với $e^2 = e$ trong $M_n(R)$ (@thm:proj-idempotent). Trên một trường, một phần tử lũy đẳng liên hợp với $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, và vết của nó là $r \cdot 1$, trong đó $r$ là hạng của nó (@prop:proj-trace-rank). @alg:proj-idempotent kiểm tra tính lũy đẳng của ma trận trên $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{Z}[\sqrt{-5}]$.
- Một môđun $P$ với $P \oplus R^m \cong R^n$ là tự do ổn định (@def:proj-stably-free). Hạt nhân của một hàng unimodular là tự do ổn định (@eq:proj-unimodular), và trên mặt cầu, hạt nhân của $(x, y, z)$ là tự do ổn định và không tự do, theo định lý quả cầu lông (@prop:proj-sphere). Trên $k[x_1, \dots, x_n]$, mọi môđun xạ ảnh hữu hạn sinh đều tự do (@thm:proj-quillen-suslin).
- Một giải thức xạ ảnh thay một môđun bằng một phức khớp gồm các môđun xạ ảnh (@def:proj-resolution). Trên một miền iđêan chính, dạng chuẩn Smith cho một giải thức như vậy có độ dài nhiều nhất $1$, vì một môđun con của một môđun tự do là tự do (@thm:snf-submodule-free, @alg:proj-resolution). Phức Koszul là một giải thức của $k$ trên $k[x, y]$ có độ dài $2$ (@thm:proj-koszul), định lý của Hilbert chặn độ dài bởi $n$ trên $k[x_1, \dots, x_n]$ (@thm:proj-syzygy), và trên $k[x]/(x^2)$, giải thức của $k$ không bao giờ dừng (@prop:proj-periodic).
