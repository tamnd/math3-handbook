---
title: "Máy vectơ hỗ trợ"
source: content/C5-data-analysis/11-kernel-methods/05-krn-svm.md
source_hash: "6fb4e591"
translator: agent
reviewed_by: ""
---

C4 đã suy ra máy vectơ hỗ trợ cho các điểm $x_i \in \mathbb{R}^p$ (ở đó là $a_i$) với các nhãn $y_i \in \{-1, +1\}$. Lề mềm @eq:ldual-soft-margin của nó cực tiểu hóa $\frac12 \lVert w \rVert^2 + C \sum_i \xi_i$ với ràng buộc $y_i (\langle w, x_i \rangle + \beta) \ge 1 - \xi_i$ và $\xi \ge 0$. Bài toán đối ngẫu của nó là @eq:ldual-svm-dual với hộp $0 \le \lambda_i \le C$ (@prop:ldual-svm-dual), và @alg:ldual-svm-coordinate giải bài toán đối ngẫu theo từng cặp nhân tử một. Mục này chuyển phương pháp vào một RKHS và chứng minh rằng hạch chỉ đi vào thông qua ma trận Gram.

## Hàm mất mát bản lề

Một bộ phân loại $g = f + \beta$ dự đoán nhãn của $x$ bằng dấu của $g(x)$. Trên một điểm có nhãn $(x, y)$, *lề* của nó là $m = y \, g(x)$: dương khi dấu đúng, và lớn khi điểm nằm xa về phía đúng.

::: definition def:krn-hinge (Hàm mất mát bản lề)
**Hàm mất mát bản lề** của một lề $m \in \mathbb{R}$ là $\max(0, 1 - m)$.
:::

::: lean def:krn-hinge
:::

Hàm mất mát bản lề nằm trên hàm mất mát 0-1, hàm bằng 1 khi $m \le 0$ và bằng 0 khi $m > 0$, nên tổng các hàm mất mát bản lề chặn trên số lỗi huấn luyện. @fig:krn-hinge so sánh nó với hai hàm mất mát lồi khác được dùng thay cho hàm mất mát 0-1.

::: figure fig:krn-hinge {fig=c5-krn-hinge width=0.95}
Bốn hàm mất mát theo lề $m$: hàm mất mát 0-1, hàm mất mát bản lề $\max(0, 1 - m)$, hàm mất mát logistic $\log_2(1 + e^{-m})$, bằng 1 tại $m = 0$, và hàm mất mát bình phương $(1 - m)^2$, tăng trở lại khi $m > 1$. Ba hàm sau nằm trên hàm mất mát 0-1.
:::

Lề mềm chính là hàm mất mát bản lề dưới một hình thức khác. Với $w$ và $\beta$ cố định, hàm mục tiêu tăng theo $\xi_i$, nên $\xi_i$ tốt nhất là số lớn hơn trong hai cận $1 - y_i (\langle w, x_i \rangle + \beta)$ và 0 của nó, tức là hàm mất mát bản lề của lề của $x_i$. Khử $\xi$ đi, bài toán @eq:ldual-soft-margin trở thành bài toán cực tiểu hóa $\frac12 \lVert w \rVert^2 + C \sum_i \max(0, 1 - y_i (\langle w, x_i \rangle + \beta))$, không có ràng buộc.

## Dạng hạch

Trong RKHS của hạch tuyến tính, chuẩn của $\langle w, \cdot \rangle$ là $\lVert w \rVert$ (@sec:krn-rkhs), điều này gợi ý dạng tổng quát.

::: definition def:krn-soft-svm (Máy vectơ hỗ trợ lề mềm)
Cho $k$ là một hạch xác định dương trên $\mathcal{X}$ với RKHS $\mathcal{H}$, cho $(x_i, y_i)$, $i = 1, \dots, n$, là các điểm có nhãn với $y_i \in \{-1, +1\}$, và cho $C > 0$. **Máy vectơ hỗ trợ lề mềm** cực tiểu hóa
$$ \frac12 \lVert f \rVert_{\mathcal{H}}^2 + C \sum_{i = 1}^n \max\big(0, \, 1 - y_i (f(x_i) + \beta)\big) $$ {#eq:krn-soft-svm}
trên $f \in \mathcal{H}$ và $\beta \in \mathbb{R}$, và nó phân loại $x$ theo dấu của $f(x) + \beta$.
:::

::: lean def:krn-soft-svm
:::

::: theorem thm:krn-svm-dual (Bài toán đối ngẫu hạch) {lean="none: thư viện này có đối ngẫu yếu và tính duy nhất của điểm cực tiểu, nhưng chưa có đối ngẫu mạnh"}
Trong @def:krn-soft-svm, giả sử cả hai nhãn đều xuất hiện, và cho $K$ là ma trận Gram của các điểm.

1. Bài toán @eq:krn-soft-svm có một điểm cực tiểu $(f^*, \beta^*)$, và $f^*$ là duy nhất.
2. Bài toán đối ngẫu
$$ \text{maximize } \sum_i \lambda_i - \frac12 \sum_{i, l} \lambda_i \lambda_l \, y_i y_l \, K_{il} \quad \text{subject to} \quad 0 \le \lambda_i \le C , \quad \sum_i \lambda_i y_i = 0 $$ {#eq:krn-svm-dual}
có một điểm cực đại, giá trị của nó bằng giá trị nhỏ nhất của @eq:krn-soft-svm, và với mọi điểm cực đại $\lambda^*$
$$ f^*(x) + \beta^* = \sum_{i = 1}^n \lambda^*_i y_i \, k(x, x_i) + \beta^* . $$
:::

::: proof
*Các điểm có cùng ma trận Gram.* Theo định lý phổ, $K = \sum_j \mu_j u_j u_j^{\mathsf T}$ với $\mu_j \ge 0$. Cho $a_i \in \mathbb{R}^n$ là vectơ có các phần tử $\sqrt{\mu_j} \, u_{ji}$. Khi đó $\langle a_i, a_l \rangle = K_{il}$.

*Đưa về C4.* Hàm mục tiêu có dạng @eq:krn-penalized với một hệ số chặn và $\Omega(t) = t^2 / 2$, nên theo @thm:krn-representer ta có thể lấy $f = \sum_l c_l k(\cdot, x_l)$. Đặt $w = \sum_l c_l a_l$. Theo @eq:krn-finite, $f(x_i) = (K c)_i = \langle w, a_i \rangle$ và $\lVert f \rVert_{\mathcal{H}}^2 = c^{\mathsf T} K c = \lVert w \rVert^2$. Vậy trên các $f$ này, hàm mục tiêu bằng hàm mục tiêu của bài toán lề mềm cho các điểm $a_i$, với $\xi$ đã được khử, tại $w$ thuộc bao tuyến tính của các $a_i$. Một vectơ $w$ nằm ngoài bao tuyến tính là tổng của hình chiếu của nó lên bao tuyến tính và một phần trực giao với mọi $a_i$. Phần đó không làm thay đổi $\langle w, a_i \rangle$ nào và chỉ làm tăng $\lVert w \rVert^2$. Vậy hai bài toán có cùng giá trị nhỏ nhất, và một điểm cực tiểu $w^*$ trong $\mathbb{R}^n$ nằm trong bao tuyến tính và cho một điểm cực tiểu $f^*$.

*Sự tồn tại.* Điểm $w = 0$, $\beta = 0$, $\xi_i = 2$ là chấp nhận được với giá trị $2 C n$. Trên các điểm chấp nhận được có giá trị không quá $2 C n$, ta có $\lVert w \rVert^2 \le 4 C n$ và $0 \le \xi_i \le 2 n$. Một điểm có $y_i = 1$ cho $\beta \ge 1 - \xi_i - \langle w, a_i \rangle$, và một điểm có $y_l = -1$ cho $\beta \le \xi_l - 1 - \langle w, a_l \rangle$. Vậy tập này đóng và bị chặn, và hàm mục tiêu liên tục đạt giá trị nhỏ nhất trên nó. Hàm mục tiêu lồi ngặt theo $w$, nên $w^*$ là duy nhất, và $f^*$ cũng duy nhất trong số các điểm cực tiểu thuộc bao tuyến tính $S$ của các $k(\cdot, x_i)$. Vì $\Omega(t) = t^2 / 2$ tăng ngặt với $t \ge 0$, phần 2 của @thm:krn-representer đặt mọi điểm cực tiểu vào $S$, nên $f^*$ là duy nhất.

*Đối ngẫu.* Cùng điểm đó thỏa các bất đẳng thức ngặt $y_i (\langle w, a_i \rangle + \beta) = 0 > 1 - \xi_i = -1$ và $\xi_i > 0$, nên nó thỏa điều kiện Slater. Theo @thm:ldual-strong-duality, bài toán đối ngẫu có một điểm cực đại và có cùng giá trị. Bài toán đối ngẫu của bài toán lề mềm là @eq:ldual-svm-dual với hộp, và $\lVert \sum_i \lambda_i y_i a_i \rVert^2 = \sum_{i, l} \lambda_i \lambda_l y_i y_l K_{il}$ biến nó thành @eq:krn-svm-dual. Với một điểm cực đại $\lambda^*$, điểm cực tiểu $(w^*, \beta^*, \xi^*)$ cực tiểu hóa hàm Lagrange tại $\lambda^*$ (@thm:kkt-convex-slater). Hàm Lagrange bằng $\frac12 \lVert w \rVert^2 - \sum_i \lambda^*_i y_i \langle w, a_i \rangle$ cộng các số hạng không chứa $w$, nên $w^* = \sum_i \lambda^*_i y_i a_i$. Khi đó $f^*(x) = \sum_i \lambda^*_i y_i k(x, x_i)$, đó chính là khẳng định.
:::

Hàm quyết định cần $k(x, x_i)$ cho các điểm có $\lambda^*_i > 0$, tức là [[support-vector|các vectơ hỗ trợ]]. Điều kiện bù của C4 cho biết đó là những điểm nào.

::: proposition prop:krn-support-vectors (Các vectơ hỗ trợ và điều kiện KKT)
Cho $(f^*, \beta^*)$ và $\lambda^*$ như trong @thm:krn-svm-dual, và cho $m_i = y_i (f^*(x_i) + \beta^*)$. Khi đó
$$ \lambda^*_i = 0 \Rightarrow m_i \ge 1 , \qquad 0 < \lambda^*_i < C \Rightarrow m_i = 1 , \qquad \lambda^*_i = C \Rightarrow m_i \le 1 . $$
Vậy một điểm có $m_i > 1$ thì có $\lambda^*_i = 0$, một điểm có $m_i < 1$ thì có $\lambda^*_i = C$, và $\beta^* = y_i - f^*(x_i)$ với mỗi $i$ có $0 < \lambda^*_i < C$.
:::

::: proof
Cho $\eta_i \ge 0$ là nhân tử của $\xi_i \ge 0$. Như trong C4, điều kiện dừng theo $\xi_i$ cho $\lambda^*_i + \eta^*_i = C$, và theo @thm:kkt-convex-slater, điều kiện bù cho $\lambda^*_i (1 - \xi^*_i - m_i) = 0$ và $\eta^*_i \xi^*_i = 0$. Nếu $\lambda^*_i < C$ thì $\eta^*_i > 0$, nên $\xi^*_i = 0$ và tính chấp nhận được cho $m_i \ge 1$. Nếu $\lambda^*_i > 0$ thì $m_i = 1 - \xi^*_i \le 1$. Cả hai đều đúng khi $0 < \lambda^*_i < C$, nên $m_i = 1$, và khi đó $f^*(x_i) + \beta^* = y_i$ vì $y_i^2 = 1$.
:::

::: lean prop:krn-support-vectors
:::

## Tối ưu cực tiểu tuần tự

Viết $G_i = 1 - y_i \sum_l \lambda_l y_l K_{il}$, đạo hàm riêng của hàm mục tiêu đối ngẫu theo $\lambda_i$. Khi đó $f(x_i) = y_i (1 - G_i)$, và $m_i \ge 1$ trở thành $y_i \beta \ge G_i$. Sắp xếp các điều kiện của @prop:krn-support-vectors theo dấu của $y_i$. Chúng đúng với một $\beta$ nào đó khi và chỉ khi $\beta \ge y_i G_i$ với $i$ thuộc
$$ I_{\mathrm{up}} = \{i : y_i = 1, \lambda_i < C\} \cup \{i : y_i = -1, \lambda_i > 0\} , $$
và $\beta \le y_i G_i$ với $i$ thuộc $I_{\mathrm{low}}$, chính tập đó với $C$ và $0$ đổi chỗ cho nhau. Đây là các chỉ số mà tại đó $\lambda_i$ có thể dịch chuyển một lượng $+y_i t$, hoặc một lượng $-y_i t$, với một $t > 0$ nhỏ. Vậy một $\lambda$ chấp nhận được thỏa các điều kiện KKT khi và chỉ khi $\max_{I_{\mathrm{up}}} y_i G_i \le \min_{I_{\mathrm{low}}} y_i G_i$.

Phương pháp của Platt thay đổi mỗi lần hai nhân tử [@platt1998]. Dịch chuyển $\lambda_r$ một lượng $y_r t$ và $\lambda_s$ một lượng $-y_s t$, cách này giữ nguyên $\sum_i \lambda_i y_i$. Hàm mục tiêu đối ngẫu thay đổi dọc theo đường này với hệ số góc $y_r G_r - y_s G_s$ tại $t = 0$ và đạo hàm cấp hai $-(K_{rr} + K_{ss} - 2 K_{rs})$. Trong khi C4 lần lượt lấy mọi cặp, ở đây ta lấy cặp vi phạm điều kiện nhiều nhất, với $r$ là chỉ số của $y_i G_i$ lớn nhất trong $I_{\mathrm{up}}$ và $s$ là chỉ số của giá trị nhỏ nhất trong $I_{\mathrm{low}}$.

::: algorithm alg:krn-svm-smo (SMO cho bài toán đối ngẫu hạch)
Đầu vào: ma trận Gram $K$, các nhãn $y$, cận $C$, một dung sai $\tau > 0$.
1. $\lambda \leftarrow 0$, $G \leftarrow \mathbf{1}$
2. lặp lại:
3. $\quad r \leftarrow \arg\max_{i \in I_{\mathrm{up}}} y_i G_i$, $\; s \leftarrow \arg\min_{i \in I_{\mathrm{low}}} y_i G_i$, $\; \delta \leftarrow y_r G_r - y_s G_s$
4. $\quad$ nếu $\delta \le \tau$: dừng
5. $\quad t \leftarrow \delta / (K_{rr} + K_{ss} - 2 K_{rs})$, hoặc $+\infty$ khi mẫu số bằng 0, rồi cắt bớt sao cho $\lambda_r + y_r t$ và $\lambda_s - y_s t$ nằm trong $[0, C]$
6. $\quad \lambda_r \leftarrow \lambda_r + y_r t$, $\; \lambda_s \leftarrow \lambda_s - y_s t$, $\; G_i \leftarrow G_i - t \, y_i (K_{ir} - K_{is})$ với mọi $i$
7. $\beta \leftarrow$ trung bình của $y_i G_i$ trên các $i$ có $0 < \lambda_i < C$, hoặc trung điểm của hai cận khi không có chỉ số nào như vậy
:::

Hàm `SMO` của gói `kernel` làm theo thuật toán này. Bước 6 của nó là:

```go file=examples/C5/kernel/smo.go region=krn-svm-smo
lam[r] += y[r] * t
lam[s] -= y[s] * t
for i := 0; i < n; i++ {
    G[i] -= t * y[i] * (K[i][r] - K[i][s])
}
```

Mỗi bước tốn $O(n)$ phép toán và làm tăng hàm mục tiêu đối ngẫu. Chương trình không bao giờ lập ra $w$; nó lưu $G$ thay cho vectơ đó.

## Ba ví dụ

@fig:krn-svm chạy phương pháp với hạch tuyến tính và $C = 1$ trên 40 điểm mô phỏng thuộc hai đám chồng lên nhau (hạt giống 20261226). Nó tìm được $w = (1.1726, 0.8966)$, $\beta = -2.9080$ và 8 vectơ hỗ trợ. Ba vectơ có $0 < \lambda_i < C$ và nằm trên các mép của dải; trong 5 vectơ có $\lambda_i = C$, 4 vectơ nằm trong dải và 1 vectơ nằm ở phía sai.

::: figure fig:krn-svm {fig=c5-krn-svm width=0.95}
Máy vectơ hỗ trợ lề mềm với hạch tuyến tính và $C = 1$ trên 40 điểm mô phỏng: 20 điểm có nhãn $-1$ quanh $(0, 0)$ (rỗng) và 20 điểm có nhãn $+1$ quanh $(2.5, 2.5)$ (đặc). Đường nét liền là $\langle w, x \rangle + \beta = 0$ và các đường nét đứt là các mức $\pm 1$, tạo thành một dải có độ rộng $2 / \lVert w \rVert = 1.355$. 8 vectơ hỗ trợ được khoanh tròn. Một điểm đặc không được khoanh tròn nằm hơi ra ngoài dải, với lề 1.216.
:::

@fig:krn-svm-rings quay lại các vành với hạch Gauss độ rộng 1 và $C = 10$. SMO dừng khi $\delta \le 10^{-9}$, và các điều kiện KKT đúng với sai số $10^{-6}$ khi được kiểm tra lại từ đầu bằng $K$. Có 23 vectơ hỗ trợ, không vectơ nào có $\lambda_i = C$, nên bộ phân loại tách được các vành huấn luyện. Nó không mắc lỗi nào trên 300 điểm kiểm tra, so với 104 lỗi của hạch tuyến tính trong @sec:krn-opening.

::: figure fig:krn-svm-rings {fig=c5-krn-svm-rings width=0.95}
Máy vectơ hỗ trợ với hạch Gauss trên các vành mô phỏng, với độ rộng 1 và $C = 10$. Đường cong nét liền là biên $f(x) + \beta = 0$, cách tâm từ 1.75 đến 2. Các đường cong nét đứt là các mức $\pm 1$: mức $+1$ chạy dọc mép ngoài của vành trong, còn mức $-1$ nằm sát bên trong vành ngoài và lại xuất hiện thành các cung bên ngoài vành này. 23 vectơ hỗ trợ được khoanh tròn.
:::

Các khối u của Chương 5 là 569 khối u vú, 212 ác tính và 357 lành tính, được đo từ ảnh [@street1993]. Như Chương 5, ta dùng 10 phép đo có tên kết thúc bằng `_mean`, và gán cho các khối u ác tính nhãn $+1$. Một phép chia ngẫu nhiên (hạt giống 20261111) đặt 400 khối u vào tập huấn luyện và 169 khối u, trong đó 59 khối u ác tính, vào tập kiểm tra. Mỗi phép đo được chuẩn hóa bằng trung bình và độ lệch chuẩn của tập huấn luyện (@def:dmx-standardized).

@fig:krn-tumours cho thấy số lỗi kiểm tra với 25 cặp độ rộng và mức phạt. Cặp tốt nhất, $\sigma = 2$ và $C = 1$, mắc 5 lỗi: 3 khối u ác tính bị xếp là lành tính và 2 khối u lành tính bị xếp là ác tính. Nó có 118 vectơ hỗ trợ, trong đó 69 vectơ ở $C$. Hạch tuyến tính với $C = 1$ mắc 11 lỗi. Một cặp được chọn bằng cách đọc trên tập kiểm tra cho kết quả lạc quan; @exr:krn-tumour-cv chọn cặp này bằng kiểm định chéo.

::: figure fig:krn-tumours {fig=c5-krn-tumours width=0.95}
Số lỗi kiểm tra của máy vectơ hỗ trợ với hạch Gauss trên 169 khối u kiểm tra, với các độ rộng $\sigma = 0.5, 1, 2, 4, 8$ (các hàng) và các mức phạt $C = 0.1, 1, 10, 100, 1000$ (các cột). Ô càng đậm thì càng ít lỗi. Số lỗi ít nhất, 5 lỗi, nằm ở $\sigma = 2$ và $C = 1$. Ô tại $\sigma = 0.5$ và $C = 0.1$ xếp cả 59 khối u ác tính là lành tính.
:::

::: check chk:krn-svm
1. Tìm hàm mất mát bản lề của các lề $-1$, $0.5$ và $2$.
2. Trong @fig:krn-svm, những điểm nào sẽ làm thay đổi lời giải nếu chúng dịch chuyển một chút?
3. Vì sao @alg:krn-svm-smo giữ đẳng thức $\sum_i \lambda_i y_i = 0$ ở mọi bước?
:::
