---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/06-multipliers/summary.md
source_hash: "03bd55b9"
translator: agent
reviewed_by: ""
---

- Một hàm bị chặn $m$ là một nhân tử trên $L^p$ nếu $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$. Các chuẩn bằng nhau với $p$ và $p'$, và nhỏ nhất với $p = 2$. Chúng không thay đổi qua các phép đổi biến tuyến tính của $\xi$, và các cận chuyển qua giới hạn (@prop:hml-rules).
- Không gian $\mathcal{M}_1$ gồm các biến đổi của độ đo (@prop:hml-one). Ký hiệu $e^{i\xi^2}$ là một nhân tử chỉ khi $p = 2$ (@prop:hml-chirp).
- Các phép cắt theo nửa không gian, khoảng và đa giác có các cận không phụ thuộc vào kích thước hay vị trí của chúng (@prop:hml-polygon). Trên đường thẳng biến phân bị chặn là đủ (@prop:hml-bounded-variation).
- Nếu $|m| \le A$ và biến phân của $m$ trên mỗi khoảng nhị phân không quá $A$, thì $\lVert m \rVert_{\mathcal{M}_p} \le C_p A$ (@thm:hml-marcinkiewicz).
- Trong $\mathbb{R}^n$ điều kiện $|\partial^\beta m| \le A |\xi|^{-|\beta|}$ với $|\beta| \le [\frac n2] + 1$ là đủ, và chỉ cần điều kiện đó cho trung bình của bình phương trên mỗi quãng tám (@thm:hml-mikhlin).
- Với $1 < p < \infty$ các không gian $H^{k,p}$ và $W^{k,p}$ bằng nhau, và các đạo hàm $\partial_j^k$ kiểm soát mọi đạo hàm khác (@thm:hml-bessel-potential).
- Nếu mỗi biến có tỉ lệ riêng, điều kiện đúng dùng các đạo hàm cấp nhiều nhất là một theo mỗi biến và các hình chữ nhật nhị phân (@thm:hml-product). Nó cho các cận với phương trình truyền nhiệt (@eq:hml-heat-estimate).
- Một nhân tử liên tục tại các số nguyên cho một nhân tử trên hình xuyến, với chuẩn không lớn hơn (@thm:hml-transference). Vậy các tổng Fourier trên các hình vuông hội tụ trong $L^p$ (@cor:hml-square-sums).
- Phương pháp lũy thừa cho các cận dưới thật sự với $p$ chẵn (@prop:hml-lower-bound).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_m$ | toán tử có ký hiệu $m$ | @sec:hml-opening |
| $\mathcal{M}_p$ | không gian các nhân tử trên $L^p$, với chuẩn của chúng | @sec:hml-rules |
| $V(m)$ | biến phân của $m$ trên đường thẳng | @sec:hml-half-spaces |
| $J_s$ | toán tử có ký hiệu $(1 + \lvert \xi \rvert^2)^{s/2}$ | @sec:hml-derivatives |
| $H^{s,p}$ | không gian thế vị Bessel gồm các $u$ với $J_s u \in L^p$ | @sec:hml-derivatives |
| $W^{k,p}$ | các hàm có các đạo hàm đến cấp $k$ thuộc $L^p$ | @sec:hml-derivatives |
| $\tilde T_m$ | toán tử trên hình xuyến với các nhân tử $m(k)$ | @sec:hml-transference |
