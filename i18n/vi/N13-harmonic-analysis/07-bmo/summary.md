---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/07-bmo/summary.md
source_hash: "5f966997"
translator: agent
reviewed_by: ""
---

- Một hàm có dao động trung bình bị chặn nếu các dao động trung bình của nó trên mọi hình lập phương có cùng một cận (@def:hbm-bmo). Một ví dụ là $\log |x|$.
- Thay cho trung bình, hằng số nào cũng dùng được, sai khác một thừa số $2$ (@prop:hbm-equivalent). Trung bình trên $2^j Q$ khác trung bình trên $Q$ không quá $2^n j \lVert f \rVert_{\mathrm{BMO}}$.
- Phần của một hình lập phương mà trên đó $|f - f_Q| > \alpha$ giảm theo hàm mũ của $\alpha$ (@thm:hbm-john-nirenberg). Vậy mọi số mũ $p < \infty$ cho các nửa chuẩn tương đương (@cor:hbm-lp-norms).
- Một toán tử Calderón-Zygmund ánh xạ $L^\infty$ vào BMO, khi ta định nghĩa $Tf$ sai khác một hằng số (@thm:hbm-singular).
- Nếu $1 < p < \infty$ và $f$ thuộc một $L^{p_0}$ nào đó với $1 \le p_0 \le p$, thì $\lVert f \rVert_p \le C \lVert f^\# \rVert_p$ (@thm:hbm-fefferman-stein). Vậy các cận trên $L^2$ và từ $L^\infty$ vào BMO cho các cận trên $L^p$ với $2 < p < \infty$ (@thm:hbm-interpolation).
- Cho $1 < p < \infty$. Một độ đo trên nửa không gian thỏa mãn $\int |u|^p \, d\mu \le C \lVert f \rVert_p^p$ với mọi mở rộng Poisson khi và chỉ khi nó là một độ đo Carleson (@thm:hbm-carleson). Với $b \in \mathrm{BMO}$ độ đo $|\nabla u|^2 \, t \, dx \, dt$ là một độ đo như vậy (@thm:hbm-bmo-carleson).
- Tích para $\Pi_b$ bị chặn trên $L^2$ với $b \in \mathrm{BMO}$ (@thm:hbm-paraproduct). Tích $bf$ là $\Pi_b f + \Pi_f b + R(b, f)$ (@prop:hbm-product).
- Giao hoán tử $[b, T]$ bị chặn trên $L^p$ với $1 < p < \infty$ và $b \in \mathrm{BMO}$ (@thm:hbm-commutator), và với $T = H$ trên $L^2$ thì chỉ khi đó (@prop:hbm-commutator-converse). Với $b \in \mathrm{VMO}$ nó là compact (@cor:hbm-compact).
- Thuật toán @alg:hbm-seminorm tính nửa chuẩn nhị phân của một bảng, và @alg:hbm-paraproduct tính ba phần của một tích.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{BMO}$ | không gian các hàm có dao động trung bình bị chặn | @sec:hbm-space |
| $\lVert f \rVert_{\mathrm{BMO}}$ | dao động trung bình lớn nhất của $f$ trên các hình lập phương | @sec:hbm-space |
| $\lVert f \rVert_{\mathrm{BMO}_d}$ | cũng vậy, trên các hình lập phương nhị phân | @sec:hbm-space |
| $\mathcal{D}(Q)$ | họ các hình lập phương nhị phân của một hình lập phương $Q$ | @sec:hbm-john-nirenberg |
| $Q^*$ | hình lập phương $2 \sqrt n \, Q$ | @sec:hbm-singular |
| $f^\#$ | hàm cực đại sharp | @sec:hbm-sharp |
| $\mathcal{T}(B)$ | lều trên $B$ | @sec:hbm-carleson |
| $NF$ | hàm cực đại không tiếp tuyến của $F$ | @sec:hbm-carleson |
| $\Pi_b f$ | tích para | @sec:hbm-paraproduct |
| $R(b, f)$ | phần chéo của một tích | @sec:hbm-paraproduct |
| $[b, T]$ | giao hoán tử của một hàm và một toán tử | @sec:hbm-commutator |
| $\mathrm{VMO}$ | bao đóng của $C_c^\infty$ trong BMO | @sec:hbm-commutator |
