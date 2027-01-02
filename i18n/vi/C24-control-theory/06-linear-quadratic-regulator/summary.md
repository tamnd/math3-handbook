---
title: Tóm tắt
source: content/C24-control-theory/06-linear-quadratic-regulator/summary.md
source_hash: "e07b8c1f"
translator: agent
reviewed_by: ""
---

- Với bộ tích phân kép và chi phí $\int (x_1^2 + \rho u^2) \, dt$, điều khiển tốt nhất là một phản hồi tuyến tính, và một luật điều khiển $u = Kx$ với $A + BK$ là ma trận Hurwitz có chi phí $(x^0)^{\mathsf T} X x^0$, trong đó $X$ là nghiệm của một phương trình Lyapunov (@lem:lqrg-lyapunov).
- Trên một thời hạn hữu hạn, phương trình Riccati ma trận @eq:lqrg-riccati có một nghiệm $P(t) \succeq 0$ trên toàn bộ khoảng. Chi phí nhỏ nhất là $(x^0)^{\mathsf T} P(0) x^0$, và điều khiển tối ưu duy nhất là $u = -R^{-1} B^{\mathsf T} P x$ (@thm:lqrg-finite). Khi không có $Q \succeq 0$, nghiệm có thể bùng nổ.
- Phương trình Riccati là một hệ tuyến tính trá hình: $P = Y X^{-1}$ (@prop:lqrg-linear). Với dữ liệu hằng, ma trận Hamilton @eq:lqrg-hamiltonian có các trị riêng đi thành từng cặp $\lambda$, $-\lambda$ (@prop:lqrg-pairs).
- Trên một thời hạn vô hạn với $(A, B)$ ổn định hóa được, các nghiệm trên thời hạn hữu hạn tăng tới nghiệm nhỏ nhất $P \succeq 0$ của phương trình Riccati đại số, và $u = -R^{-1} B^{\mathsf T} P x$ là điều khiển tối ưu duy nhất (@thm:lqrg-infinite). Khi $(Q, A)$ phát hiện được, vòng kín là ma trận Hurwitz và $P$ là nghiệm $P \succeq 0$ duy nhất (@thm:lqrg-detectable).
- Không gian con ổn định của ma trận Hamilton là đồ thị của nghiệm ổn định hóa (@lem:lqrg-stable-subspace). Với $Q = C^{\mathsf T} C$, nghiệm này tồn tại khi và chỉ khi cặp $(A, B)$ ổn định hóa được và điều kiện hạng @eq:lqrg-axis-rank đúng trên trục ảo (@thm:lqrg-hamiltonian).
- Phương pháp Kleinman giải một phương trình Lyapunov ở mỗi bước. Từ một độ lợi làm ổn định, mọi độ lợi đều làm ổn định, các chi phí giảm, và sự hội tụ là bậc hai (@thm:lqrg-kleinman).
- Luật điều khiển tối ưu giữ cho vòng kín là ma trận Hurwitz với mỗi hệ số nhân độ lợi $\mu > \frac12$, và giá trị $\frac12$ là tốt nhất có thể (@thm:lqrg-margin).
- Trong thời gian rời rạc, ánh xạ Riccati @eq:lqrg-riccati-map cho lời giải trên thời hạn hữu hạn (@prop:lqrg-discrete-finite). Dưới các điều kiện (a) và (b), ánh xạ này có đúng một điểm bất động $P \succeq 0$, các phần tử lặp của nó hội tụ tới $P$ từ mỗi điểm xuất phát, và độ lợi của $P$ làm ổn định (@thm:lqrg-discrete).
- Chi phí kỳ vọng $C(K)$ của một độ lợi không lồi, nhưng $\nabla C = 2 E_K \Sigma_K$ và $C$ thỏa bất đẳng thức Polyak-Łojasiewicz (@thm:lqrg-gradient). Vì vậy dòng gradient và phương pháp hạ gradient với độ dài bước nhỏ hội tụ tới độ lợi tối ưu với tốc độ tuyến tính (@thm:lqrg-policy).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\rho$ | trọng số của lực trong chi phí của mục mở đầu | @sec:lqrg-opening |
| $Q$, $R$, $S$ | các trọng số của trạng thái, của điều khiển và của trạng thái cuối | @sec:lqrg-finite |
| $x^0$ | điểm xuất phát của một chuyển động trong thời gian liên tục | @sec:lqrg-opening |
| $P(t)$ | nghiệm của phương trình Riccati ma trận | @sec:lqrg-finite |
| $G$ | ma trận $B R^{-1} B^{\mathsf T}$ | @sec:lqrg-infinite |
| $H$ | ma trận Hamilton của bài toán | @sec:lqrg-hamiltonian |
| $J$ | chi phí của một điều khiển, với chỉ số $T$ hoặc $N$ trên một thời hạn hữu hạn; trong các mục về ma trận Hamilton, ma trận có các khối $0$, $I$, $-I$, $0$ | @sec:lqrg-opening, @sec:lqrg-hamiltonian |
| $N$ | ma trận đối xứng của bổ đề về không gian con ổn định, số bước của một thời hạn hữu hạn trong thời gian rời rạc, và trọng số của số hạng chéo trong một bài tập | @sec:lqrg-subspace, @sec:lqrg-discrete, @exr:lqrg-cross-term |
| $\operatorname{Ric}$ | ánh xạ $X \mapsto A^{\mathsf T} X + X A - X G X + Q$, vế trái của phương trình Riccati đại số | @sec:lqrg-infinite |
| $\Pi(T)$ | nghiệm trên $[0, T]$ với $S = 0$, lấy tại $t = 0$ | @sec:lqrg-infinite |
| $P_i$, $K_i$ | ma trận chi phí và độ lợi ở bước $i$ của phương pháp Kleinman | @sec:lqrg-kleinman |
| $x_0$ | điểm xuất phát trong thời gian rời rạc | @sec:lqrg-discrete |
| $\Pi_k$ | phần tử lặp $\mathcal{F}^k(0)$, ma trận chi phí của $k$ bước với $S = 0$ | @sec:lqrg-discrete |
| $\mathcal{F}$ | ánh xạ Riccati của thời gian rời rạc | @sec:lqrg-discrete |
| $M_X$, $K_X$ | ma trận $R + B^{\mathsf T} X B$ và độ lợi $-M_X^{-1} B^{\mathsf T} X A$ | @sec:lqrg-discrete |
| $A_K$ | ma trận $A + BK$ của vòng kín trong thời gian rời rạc | @sec:lqrg-discrete |
| $W$ | ma trận hiệp phương sai của nhiễu trong bài toán đối ngẫu của bộ lọc | @sec:lqrg-discrete |
| $\Sigma_0$ | ma trận $\mathbb{E}[x_0 x_0^{\mathsf T}]$ của điểm xuất phát ngẫu nhiên | @sec:lqrg-policy |
| $C(K)$ | chi phí kỳ vọng của độ lợi $K$ | @sec:lqrg-policy |
| $K^*$ | độ lợi có chi phí kỳ vọng nhỏ nhất $C^*$ | @sec:lqrg-policy |
| $\mathcal{S}$ | tập các độ lợi mà mọi trị riêng của $A + BK$ nằm trong hình tròn đơn vị mở | @sec:lqrg-policy |
| $P_K$, $\Sigma_K$ | ma trận chi phí và tổng các ma trận hiệp phương sai của trạng thái của độ lợi $K$ | @sec:lqrg-policy |
| $M_K$ | ma trận $R + B^{\mathsf T} P_K B$ | @sec:lqrg-policy |
| $E_K$ | ma trận $(R + B^{\mathsf T} P_K B) K + B^{\mathsf T} P_K A$ trong gradient | @sec:lqrg-policy |
| $\mathcal{L}_c$ | tập mức dưới $\{ K \in \mathcal{S} : C(K) \le c \}$ | @sec:lqrg-policy |
