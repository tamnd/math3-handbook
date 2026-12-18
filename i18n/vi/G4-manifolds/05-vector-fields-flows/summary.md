---
title: Tóm tắt
source: content/G4-manifolds/05-vector-fields-flows/summary.md
source_hash: "3abc3abd"
translator: agent
reviewed_by: ""
---

- Một trường vectơ trên đa tạp $M$ gán cho mỗi điểm một vectơ tiếp xúc $X_p \in T_pM$, và nó trơn khi các thành phần của nó trong mỗi bản đồ là trơn (@def:vff-vector-field). Một trường của $\mathbb{R}^N$ tiếp xúc với một đa tạp con thì thu hẹp thành một trường trơn trên đa tạp con đó (@prop:vff-restriction). Các trường quay của $S^2$, các trường hằng của mặt xuyến và trường @eq:vff-odd-field trên mọi mặt cầu chiều lẻ $S^{2n - 1}$ là các ví dụ, và hai loại sau không có không điểm (@prop:vff-odd-spheres).
- Một trường trơn tác động lên các hàm theo $(Xf)(p) = X_p f$, và các trường trơn đúng là các phép lấy đạo hàm của $C^\infty(M)$ (@prop:vff-derivation).
- Một đường cong tích phân là một đường cong với $\gamma'(t) = X_{\gamma(t)}$ (@def:vff-integral-curve). Trong một bản đồ, đây là một hệ phương trình vi phân thường, và mỗi điểm nằm trên đúng một đường cong tích phân cực đại (@thm:vff-integral-curves). Các vĩ tuyến của $S^2$ là các đường cong của trường quay. Trên mặt xuyến, các đường cong của $\partial/\partial u + \alpha \, \partial/\partial v$ là đóng khi $\alpha$ hữu tỉ và trù mật khi $\alpha$ vô tỉ (@prop:vff-kronecker). Các đường cong của $x^2 \, d/dx$ trên $\mathbb{R}$ thoát ra vô cùng trong thời gian hữu hạn.
- Dòng $\theta(t, p)$ đi theo đường cong cực đại qua $p$ trong thời gian $t$ (@def:vff-flow). Miền của nó là tập mở, $\theta$ trơn, $\theta_s \circ \theta_t = \theta_{s + t}$, và mỗi $\theta_t$ là một vi phôi $M_t \to M_{-t}$ biến $X$ thành chính nó (@thm:vff-fundamental-flows). Dòng của trường quay của $S^2$ là phép quay $R_t$.
- Một trường là đầy đủ khi mọi đường cong của nó xác định trên $\mathbb{R}$ (@def:vff-complete). Các trường có giá compact là đầy đủ, nên mọi trường trên một đa tạp compact là đầy đủ (@thm:vff-compact-complete). Một đường cong dừng lại tại một thời điểm hữu hạn thì rời khỏi mọi tập compact (@prop:vff-escape). Các trường đầy đủ chính là các nhóm một tham số các vi phôi (@prop:vff-one-parameter).
- Các trường $X$ trên $M$ và $Y$ trên $N$ liên hệ $F$ khi $dF_p(X_p) = Y_{F(p)}$ (@def:vff-related). Một vi phôi đẩy tiến mỗi trường (@def:vff-pushforward), và các trường liên hệ có các đường cong và các dòng liên hệ (@prop:vff-related-flows). Bản đồ nổi biến trường quay của $S^2$ quanh trục $z$ thành trường quay $(-u^2, u^1)$ của mặt phẳng.
- Móc Lie $[X, Y]f = X(Yf) - Y(Xf)$ lại là một trường vectơ (@def:vff-lie-bracket), với công thức @eq:vff-bracket-coordinates trong tọa độ. Nó song tuyến tính và phản đối xứng, nó thỏa đồng nhất thức Jacobi, và nó tương thích với các trường liên hệ (@thm:vff-bracket-jacobi). Các trường quay của $S^2$ có các móc Lie $[L_x, L_y] = -L_z$ và các dạng hoán vị vòng của nó (@prop:vff-rotation-brackets).
- Đi theo $X$, $Y$, $-X$ rồi $-Y$ trong thời gian $t$ thì lệch khỏi điểm xuất phát một lượng $t^2 [X, Y] + O(t^3)$ (@prop:vff-bracket-gap). Móc Lie là đạo hàm của $Y$ dọc theo dòng của $X$ (@prop:vff-lie-derivative). Hai trường đầy đủ có các dòng giao hoán khi và chỉ khi móc Lie của chúng bằng $0$ (@thm:vff-commuting-flows).
- Gần một điểm mà tại đó $X_p \ne 0$, có một bản đồ trong đó $X = \partial/\partial x^1$ (@thm:vff-flow-box). Tọa độ cực là một bản đồ như vậy cho trường quay. Gần một không điểm, các đường cong có thể là điểm đẩy, điểm hút, điểm yên ngựa hoặc tâm (@fig:vff-singular-points).
- Các trường tiếp xúc của G3 trên một mặt chính quy là các trường vectơ của chương này, và định lý Poincaré-Hopf của G3 đếm các không điểm của chúng (@sec:vff-link-g3).
- Trên máy tính, dòng được tính bằng phương pháp Runge-Kutta bậc $4$ (@alg:vff-flow), và móc Lie được tính bằng sai phân trung tâm và bằng độ hở của bốn dòng (@alg:vff-bracket).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathfrak{X}(M)$ | không gian vectơ các trường vectơ trơn trên một đa tạp $M$ | @sec:vff-fields |
| $\theta_t$ | dòng của một trường vectơ tại thời điểm $t$, một ánh xạ từ $M_t$ vào $M_{-t}$ | @sec:vff-flows |
| $F_*X$ | đẩy tiến của một trường vectơ $X$ theo một vi phôi $F$ | @sec:vff-related |
| $[X, Y]$ | móc Lie của các trường vectơ $X$ và $Y$ | @sec:vff-bracket |
