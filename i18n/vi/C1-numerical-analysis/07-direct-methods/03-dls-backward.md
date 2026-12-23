---
title: Sai số ngược của phép khử
source: content/C1-numerical-analysis/07-direct-methods/03-dls-backward.md
source_hash: "fdb89670"
translator: agent
reviewed_by: ""
---

Giải $H_8 x = b$, trong đó $H_8$ là ma trận Hilbert cấp 8 với các phần tử $1/(i + j - 1)$ được làm tròn về độ chính xác kép và $b$ là vectơ toàn số một. LU với chọn trụ một phần trả về $\hat{x}$ với sai số tương đối khoảng $10^{-8}$: một nửa số chữ số bị sai. Thế nhưng phần dư lại rất nhỏ. Sai số ngược $\lVert b - H_8 \hat{x} \rVert_\infty / (\lVert H_8 \rVert_\infty \lVert \hat{x} \rVert_\infty + \lVert b \rVert_\infty)$ vào khoảng $4 \cdot 10^{-18}$, nhỏ hơn $u$. Vậy $\hat{x}$ là nghiệm chính xác của một hệ chỉ khác hệ được lưu ở bit cuối, và các chữ số bị mất đến từ số điều kiện $\kappa_\infty(H_8) \approx 3.4 \cdot 10^{10}$, chứ không phải từ thuật toán. Mục này chứng minh rằng đây là hành vi chung của phép khử, với hệ số tăng trưởng là yếu tố duy nhất có thể làm hỏng nó.

## Định lý Wilkinson

Ta dùng [[backward-error|sai số ngược]] của Chương 1 ở dạng theo từng thành phần của @thm:dls-triangular-backward. Viết $\lvert M \rvert$ cho ma trận gồm giá trị tuyệt đối của các phần tử của $M$, và hiểu các bất đẳng thức giữa các ma trận theo từng phần tử.

::: theorem thm:dls-wilkinson (Sai số ngược của phép khử Gauss) {lean="none: chứng minh dài: quy nạp trên các bước khử trong mô hình chuẩn của thư viện này"}
Cho $A$ là một ma trận $n \times n$ với $3nu < 1$, và giả sử phép khử trong dấu phẩy động với các phép đổi hàng $P$ chạy đến cùng với các nhân tử được tính $\hat{L}$ và $\hat{U}$. Khi đó
$$ \hat{L} \hat{U} = PA + \Delta A_1 , \qquad \lvert \Delta A_1 \rvert \le \gamma_n \lvert \hat{L} \rvert \lvert \hat{U} \rvert . $$
Nếu $\hat{x}$ được tính từ $\hat{L}$ và $\hat{U}$ bằng phép thế xuôi và thế ngược, thì
$$ (A + \Delta A) \hat{x} = b , \qquad \lvert \Delta A \rvert \le \gamma_{3n} P^{\mathsf T} \lvert \hat{L} \rvert \lvert \hat{U} \rvert . $$ {#eq:dls-wilkinson}
:::

::: proof
Các phép đổi hàng là chính xác, nên ta có thể giả sử các hàng của $A$ đã được đổi chỗ trước và chứng minh kết quả cho $PA$, mà ta lại gọi là $A$. Cố định $(i, j)$ với $i \le j$. Phép khử thay đổi phần tử $a_{ij}$ ở các bước $k = 1, \dots, i - 1$ theo $s_k = \operatorname{fl}(s_{k - 1} - \operatorname{fl}(\hat{l}_{ik} \hat{u}_{kj}))$ với $s_0 = a_{ij}$, và sau đó $\hat{u}_{ij} = s_{i - 1}$. Đây là phép tính một hàng của phép thế xuôi mà không có phép chia cuối cùng. Các bước của chứng minh @thm:dls-triangular-backward cho
$$ a_{ij} = \sum_{k < i} \hat{l}_{ik} \hat{u}_{kj} (1 + \theta_{k}) + \hat{u}_{ij} (1 + \theta_{i}) , $$
trong đó mỗi $1 + \theta_k$ là một tích của không quá $n$ thừa số $1 + \delta$ với $\lvert \delta \rvert \le u$, nên $\lvert \theta_k \rvert \le \gamma_n$ theo @lem:nla-gamma. Với $i > j$, phần tử bị thay đổi ở các bước $k < j$ rồi được chia: $\hat{l}_{ij} = \operatorname{fl}(s_{j - 1} / \hat{u}_{jj})$. Đây là một hàng đầy đủ của phép thế xuôi, và cùng lập luận đó cho $a_{ij} = \sum_{k \le j} \hat{l}_{ik} \hat{u}_{kj} (1 + \theta_k)$ với $\lvert \theta_k \rvert \le \gamma_n$. Trong cả hai trường hợp, $(\hat{L} \hat{U})_{ij} - a_{ij} = -\sum_k \hat{l}_{ik} \hat{u}_{kj} \theta_k$, đại lượng này có độ lớn không quá $\gamma_n (\lvert \hat{L} \rvert \lvert \hat{U} \rvert)_{ij}$. Điều này chứng minh khẳng định thứ nhất.

Với phép giải, @thm:dls-triangular-backward cho $(\hat{L} + \Delta L) \hat{y} = Pb$ và $(\hat{U} + \Delta U) \hat{x} = \hat{y}$ với $\lvert \Delta L \rvert \le \gamma_n \lvert \hat{L} \rvert$ và $\lvert \Delta U \rvert \le \gamma_n \lvert \hat{U} \rvert$. Do đó
$$ (\hat{L} + \Delta L)(\hat{U} + \Delta U) \hat{x} = (PA + \Delta A_1 + \hat{L} \Delta U + \Delta L \hat{U} + \Delta L \Delta U) \hat{x} = Pb . $$
Bốn số hạng sai số bị chặn bởi $(3 \gamma_n + \gamma_n^{2}) \lvert \hat{L} \rvert \lvert \hat{U} \rvert$. Với $t = nu$,
$$ 3 \gamma_n + \gamma_n^{2} = \frac{3t - 2t^{2}}{(1 - t)^{2}} \le \frac{3t}{1 - 3t} = \gamma_{3n} , $$
vì nhân chéo cho $3t - 11t^{2} + 6t^{3} \le 3t - 6t^{2} + 3t^{3}$, tức là $3t^{3} \le 5t^{2}$, điều này đúng với $t < 1$. Nhân với $P^{\mathsf T}$ để được @eq:dls-wilkinson.
:::

Cận này được phát biểu theo các nhân tử được tính, nên nó là một khẳng định về độ lớn các phần tử của chúng. Nếu $\lvert \hat{L} \rvert \lvert \hat{U} \rvert$ có độ lớn cỡ $\lvert A \rvert$, phép khử ổn định ngược theo nghĩa mạnh nhất. Nếu các phần tử tăng lên, cận cũng tăng theo. Đây chính là hệ số tăng trưởng của @sec:dls-pivoting.

::: corollary cor:dls-normwise (Sai số ngược theo chuẩn) {lean="none: chứng minh cần sai số ngược của phép khử Gauss, mà thư viện này chưa phát biểu"}
Khi chọn trụ một phần, nghiệm của @thm:dls-wilkinson thỏa mãn $(A + \Delta A) \hat{x} = b$ với
$$ \lVert \Delta A \rVert_\infty \le \gamma_{3n} \, n^{2} \rho_n \lVert A \rVert_\infty , $$
trong đó $\rho_n$ là hệ số tăng trưởng của phép khử được tính.
:::

::: proof
Chọn trụ một phần cho $\lvert \hat{l}_{ij} \rvert \le 1$, nên mọi tổng hàng của $\lvert \hat{L} \rvert$ đều không quá $n$. Mọi phần tử của $\hat{U}$ là một phần tử của một trong các ma trận của phép khử, nên $\lvert \hat{u}_{ij} \rvert \le \rho_n \max \lvert a_{ij} \rvert \le \rho_n \lVert A \rVert_\infty$, và mọi tổng hàng của $\lvert \hat{U} \rvert$ đều không quá $n \rho_n \lVert A \rVert_\infty$. Chuẩn $\infty$ là tổng hàng lớn nhất, nó như nhau đối với $M$ và $\lvert M \rvert$, nó không đổi qua một phép hoán vị các hàng, và nó có tính chất nhân dưới. Vậy $\lVert \Delta A \rVert_\infty \le \gamma_{3n} \cdot n \cdot n \rho_n \lVert A \rVert_\infty$.
:::

Thừa số $n^{2}$ là trường hợp xấu nhất; các sai số làm tròn của một phép tính dài có xu hướng triệt tiêu lẫn nhau, và trong thực tế $\lVert \Delta A \rVert / \lVert A \rVert$ là một bội số vừa phải của $u$ mỗi khi $\rho_n$ nhỏ. Khó khăn thật sự là $\rho_n$, và @prop:dls-growth-bound nói rằng nó có thể bằng $2^{n - 1}$.

## Từ sai số ngược đến sai số thuận

Cận sai số ngược trở thành một cận sai số thuận nhờ định lý nhiễu của A2. Đặt $E = \Delta A$ và $e = 0$ trong @thm:man-perturbation:
$$ \frac{\lVert \hat{x} - x \rVert_\infty}{\lVert x \rVert_\infty} \le \frac{\kappa_\infty(A) \, \epsilon}{1 - \kappa_\infty(A) \, \epsilon} , \qquad \epsilon = \gamma_{3n} \, n^{2} \rho_n . $$
Nói bằng lời: sai số thuận $\lesssim$ [[condition-number|số điều kiện]] $\times$ sai số ngược. Thuật toán kiểm soát thừa số thứ hai; thừa số thứ nhất thuộc về bài toán, và không thuật toán nào trong cùng độ chính xác có thể loại bỏ nó.

@fig:dls-backward cho thấy cả hai sai số đối với các ma trận có số điều kiện cho trước. Sai số ngược hoàn toàn không phụ thuộc vào $\kappa$; sai số thuận tăng tỉ lệ với $\kappa$. Ước lượng $\kappa u$ là sát thực tế: với $\kappa \ge 10^{4}$, các sai số quan sát được nằm trong khoảng ba lũy thừa của mười bên dưới nó, và phần lớn nằm trong khoảng một lũy thừa.

::: figure fig:dls-backward {fig=c1-dls-backward width=0.9}
Sai số ngược (các chấm) và sai số thuận (các vòng tròn rỗng màu nhấn) của LU với chọn trụ một phần cho các ma trận ngẫu nhiên $20 \times 20$ với $\kappa_2(A) = 1, 10, \dots, 10^{13}$, năm ma trận cho mỗi giá trị, trên thang lũy thừa của mười ở cả hai trục. Sai số ngược luôn nhỏ hơn $u \approx 1.1 \cdot 10^{-16}$ với mọi ma trận. Sai số thuận đi theo đường nét đứt $\kappa u$: nó luôn nhỏ hơn $20 \kappa u$, và với $\kappa \ge 10^{4}$ thì lớn hơn $\kappa u / 10^{3}$.
:::

Ví dụ: với $H_8$ ở trên, $\kappa_\infty u \approx 3.4 \cdot 10^{10} \cdot 1.1 \cdot 10^{-16} \approx 3.8 \cdot 10^{-6}$, và sai số quan sát được $10^{-8}$ nhỏ hơn giá trị đó.

Phản ví dụ: một phần dư nhỏ không phải là bằng chứng của một sai số nhỏ. Với $H_8$, phần dư ở mức làm tròn, còn sai số là $10^{-8}$. Với một ma trận có điều kiện xấu, phần dư chỉ đo sai số ngược. Để biết sai số thuận, ta cần một ước lượng của $\kappa$, mà LAPACK tính từ các nhân tử với $O(n^{2})$ flop [@higham2002, Chapter 15].

::: pitfall pit:dls-residual
Một chương trình kiểm tra đáp số của nó bằng cách tính $b - A\hat{x}$ và thấy nó nhỏ là đã kiểm tra thuật toán, chứ không phải đáp số. Hãy báo cáo số điều kiện, hoặc một ước lượng của nó, bên cạnh nghiệm.
:::

::: check chk:dls-backward
1. Vì sao cận của @thm:dls-wilkinson được phát biểu với $\lvert \hat{L} \rvert \lvert \hat{U} \rvert$ mà không phải với $\lvert A \rvert$?
2. Một hệ có $\kappa_\infty(A) = 10^{6}$ và $\rho_n = 4$. LU với chọn trụ một phần cho khoảng bao nhiêu chữ số đúng trong độ chính xác kép?
3. Sai số nào trong hai sai số ở @fig:dls-backward sẽ thay đổi nếu ta dùng chọn trụ toàn phần?
:::
