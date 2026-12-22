---
title: "Tóm tắt"
source: content/N11-elliptic-equations/06-schauder-estimates/summary.md
source_hash: "4dbf7c29"
translator: agent
reviewed_by: ""
---

- Vế phải liên tục không cho các đạo hàm cấp hai liên tục. Với $u = xy \sqrt{-\log r}$, Laplacian liên tục và $\partial_{12} u$ không bị chặn (@prop:esc-counterexample). Các hệ số liên tục cũng chưa đủ (@ex:esc-continuous-coefficient).
- Các không gian $C^{m,\gamma}(\bar U)$ đầy đủ, mỗi dãy bị chặn có một dãy con hội tụ với các số mũ nhỏ hơn, và $\nabla u$ và $D^2 u$ được kiểm soát bởi $[D^2 u]_\gamma$ và $\sup |u|$ (@prop:esc-rules, @prop:esc-compact, @lem:esc-interpolation).
- Một hàm liên tục Hölder với số mũ $\gamma > 0$ khi và chỉ khi $J(u, B_r(x)) \le M^2 r^{n + 2\gamma}$ với mọi hình cầu nhỏ (@thm:esc-campanato). Với $\gamma = 0$, hàm $\log |x|$ là một phản ví dụ.
- Với hệ số hằng, $J(\nabla v, B_r)$ giảm như $r^{n+2}$ (@lem:esc-decay). Một sai số cỡ $R^b$ với $b < n + 2$ trở thành $r^b$ nhờ phép lặp trên các thang (@lem:esc-iteration).
- Đóng băng hệ số chuyển $(A(x_0) - A) \nabla u$ sang vế phải (@eq:esc-frozen). Với $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$, trong đó $A, F \in C^{0,\gamma}$ và $f \in L^\infty$, điều này cho $u \in C^{1,\gamma}$ (@thm:esc-divergence).
- Ước lượng bên trong là $\lVert u \rVert_{C^{2,\gamma}(\bar B_{1/2})} \le C (\sup |u| + \lVert f \rVert_{C^{0,\gamma}})$ với $Lu = f$ trong $B_1$ (@thm:esc-interior). Một phép phản xạ cho kết quả tương tự trong các nửa hình cầu, và một phủ cho ước lượng toàn cục (@thm:esc-global). Biên phải thuộc lớp $C^{2,\gamma}$. Với $c \ge 0$, có thể bỏ số hạng $\sup |u|$.
- Nếu $\lVert x \rVert \le K \lVert L_t x \rVert$ với mọi toán tử $L_t$ giữa $L_0$ và $L_1$, và nếu $L_0$ là toàn ánh, thì $L_1$ là toàn ánh (@thm:esc-continuity). Vậy $Lu = f$ trong $U$, $u = G$ trên $\partial U$ có đúng một nghiệm trong $C^{2,\gamma}(\bar U)$ nếu $c \ge 0$ và $\partial U$ thuộc lớp $C^\infty$ (@thm:esc-solvability). Với $c$ tổng quát có một định lý luân phiên (@cor:esc-fredholm).
- Dữ liệu có thêm $k$ đạo hàm cho một nghiệm có thêm $k$ đạo hàm (@thm:esc-higher). Các nghiệm yếu bị chặn của $-\Delta u = f(u)$ với $f$ trơn là trơn (@prop:esc-semilinear).
- Các tích phân trên hai hình cầu đo một số mũ (@alg:esc-oscillation), và phương pháp liên tục chạy trên máy tính bằng những bước có độ dài không phụ thuộc vào lưới (@alg:esc-continuation).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | một toán tử eliptic cấp hai | @sec:esc-interior |
| $\Lambda$ | một cận cho chuẩn của các hệ số của một toán tử trong một không gian Hölder | @sec:esc-interior |
| $C^{m,\gamma}(\bar U)$ | các hàm có các đạo hàm tới cấp m, trong đó các đạo hàm cấp m liên tục Hölder | @sec:esc-spaces |
| $[u]_\gamma$ | nửa chuẩn Hölder của u với số mũ gamma | @sec:esc-spaces |
| $J(g, E)$ | tích phân trên E của bình phương khoảng cách từ g tới trung bình của nó, viết là J(g, E) | @sec:esc-campanato |
| $J_n(g, E)$ | tích phân nhỏ nhất trên E của bình phương khoảng cách từ g tới một bội của vectơ đơn vị cuối cùng, viết là J_n(g, E) | @sec:esc-boundary |
| $L_t$ | toán tử (1 - t) L_0 + t L_1 giữa hai toán tử | @sec:esc-continuity |
