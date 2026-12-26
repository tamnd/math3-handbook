---
title: Vượt qua cận
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/05-cgm-superlinear.md
source_hash: "c3c52fa0"
translator: agent
reviewed_by: ""
---

Cận @eq:cgm-bound chỉ thấy hai đầu của phổ. CG thấy toàn bộ phổ, thông qua @eq:cgm-minmax. Các đa thức khác trong @eq:cgm-minmax cho cận tốt hơn khi các trị riêng không trải đều trên $[\lambda_1, \lambda_n]$.

## Giá trị ngoại lai

Một giá trị ngoại lai lớn tốn nhiều nhất một bước. C1 (@exr:itm-cg-cluster) đã gặp cách đếm này; ở đây ta chứng minh nó.

::: theorem thm:cgm-outlier (Một giá trị ngoại lai lớn) {lean="none: the bound needs the optimality of CG over polynomials in the A-norm, and the CG iteration is not modelled in Lean"}
Giả sử các trị riêng của $A$ là $\lambda_n$ và các trị riêng khác nằm trong $[a, b]$, với $0 < a < b < \lambda_n$. Khi đó với $k \ge 1$
$$ \frac{\lVert e_k \rVert_A}{\lVert e_0 \rVert_A} \le \frac{1}{T_{k - 1}\bigl( (b + a)/(b - a) \bigr)} \le 2 \sigma_{b/a}^{k - 1} , $$
trong đó $\sigma_{b/a}$ là $\sigma$ của @eq:cgm-sigma với $\kappa = b/a$.
:::

::: proof
Lấy $q(x) = (1 - x/\lambda_n) \, p^{*}_{k - 1}(x)$ với $p^{*}_{k - 1}$ của @eq:cgm-pstar cho $[a, b]$. Khi đó $q \in \mathcal{P}_k^0$ và $q(\lambda_n) = 0$. Với $a \le x \le b$ ta có $0 < 1 - x/\lambda_n < 1$, nên $\lvert q(x) \rvert \le 1/T_{k - 1}(\gamma)$. Áp dụng @eq:cgm-minmax và @eq:cgm-minmax-value.
:::

Vậy một giá trị ngoại lai lớn tốn nhiều nhất một bước, dù nó lớn đến đâu. Một giá trị ngoại lai nhỏ thì khác. Với $q(x) = (1 - x/\lambda_1) p^{*}_{k - 1}(x)$ và các trị riêng khác trong $[a, b]$, thừa số $\lvert 1 - x/\lambda_1 \rvert$ lớn tới $(b - \lambda_1)/\lambda_1$ trên $[a, b]$. Cận bị nhân với thừa số này.

@fig:cgm-outliers cho thấy cả hai trường hợp. Với 100 trị riêng cách đều trong $[1, 10]$, CG cần 29 bước để đạt $10^{-8}$. Thay trị riêng lớn nhất bằng 1000 vẫn giữ 29 bước, và đường cong nằm dưới cận của @thm:cgm-outlier. Thay trị riêng nhỏ nhất bằng 0.01 cho thừa số $999$, khiến cận tốn thêm khoảng 11 bước, và CG cần 35 bước.

::: figure fig:cgm-outliers {fig=c3-cgm-outliers width=0.85}
CG với trực giao hóa lại đầy đủ trên bốn ma trận đường chéo cấp 100. Các trị riêng cách đều trong $[1, 10]$, như vậy nhưng với trị riêng lớn nhất thay bằng 1000 hoặc trị riêng nhỏ nhất thay bằng 0.01, hoặc nằm trong bốn cụm có độ rộng 2 phần trăm quanh 1, 2, 5 và 10. Số bước để đạt $10^{-8}$ là 29, 29, 35 và 16. Đường đứt nét là @eq:cgm-bound với $\kappa = 10$.
:::

## Các cụm

::: proposition prop:cgm-cluster (Các trị riêng tụ thành cụm) {lean="none: the bound needs the optimality of CG over polynomials in the A-norm, and the CG iteration is not modelled in Lean"}
Giả sử mỗi trị riêng của $A$ thỏa $\lvert \lambda - c_i \rvert \le \delta c_i$ với một trong các tâm $c_1, \dots, c_m > 0$, trong đó $0 < \delta < 1$. Gọi $C$ là giá trị lớn nhất của $\prod_{j \ne i} \lvert 1 - \lambda / c_j \rvert$ trên các trị riêng $\lambda$ gần $c_i$ và trên mọi $i$. Khi đó $\lVert e_m \rVert_A \le C \delta \lVert e_0 \rVert_A$.
:::

::: proof
Lấy $q(\lambda) = \prod_{i = 1}^{m} (1 - \lambda / c_i) \in \mathcal{P}_m^0$. Tại một trị riêng gần $c_i$, thừa số thứ $i$ có độ lớn nhiều nhất là $\delta$, và các thừa số còn lại cho nhiều nhất là $C$. Áp dụng @eq:cgm-minmax.
:::

Mỗi cụm hẹp tác động gần như một trị riêng, nên $m$ cụm tốn khoảng $m$ bước cho mỗi lần giảm theo thừa số $C\delta$. Trong @fig:cgm-outliers, bốn cụm cần 16 bước, trong khi một khoảng duy nhất với $\kappa$ xấp xỉ như vậy cần 29 bước.

## Hội tụ siêu tuyến tính

Bài toán mẫu của @fig:cgm-opening không có giá trị ngoại lai, vậy mà CG vẫn tăng tốc. Lý do nằm ở @eq:cgm-ritz-poly. Các giá trị Ritz ở hai đầu hội tụ trước (@thm:arn-kaniel-paige, áp dụng cho $-A$ ở đầu dưới). Khi một giá trị Ritz $\theta$ đã gần $\lambda_1$, thừa số $1 - \lambda/\theta$ của $p_k$ gần như loại $\lambda_1$ khỏi @eq:cgm-weighted. Từ đó trở đi CG hành xử như thể trị riêng nhỏ nhất là $\lambda_2$.

A. van der Sluis và H. A. van der Vorst đã làm cho điều này chính xác [@vandersluisvandervorst1986]. Kết quả của họ, phát biểu bằng lời, bắt đầu tại một bước $k$ mà ở đó giá trị Ritz nhỏ nhất đã gần $\lambda_1$. Từ đó sai số giảm ít nhất xấp xỉ nhanh bằng sai số của CG cho một ma trận không có $\lambda_1$, khởi đầu từ $e_k$. Thừa số giữa hai sai số tiến tới 1 khi giá trị Ritz tiến tới $\lambda_1$. Điều tương tự đúng cho nhiều trị riêng ở một trong hai đầu. Vậy tốc độ được cải thiện khi số điều kiện hiệu dụng $\lambda_n / \lambda_{j + 1}$ giảm dần, từng bước một.

@fig:cgm-superlinear cho thấy điều này. Ma trận có các trị riêng 1, 2 và 4, cùng 397 trị riêng nữa trong $[10, 1000]$, nên $\kappa = 1000$. Cho đến bước 50, sai số giảm với tốc độ xấp xỉ $\sigma = 0.9387$ ứng với $\kappa = 1000$. Tại bước 68, ba giá trị Ritz nhỏ nhất nằm trong phạm vi 1 phần trăm của 1, 2 và 4. Từ bước 70 đến 110, sai số giảm nhanh hơn tốc độ $0.8182$ ứng với $\kappa = 100$, là tốc độ của $[10, 1000]$. CG đạt $10^{-10}$ tại bước 133, trong khi cận cần 375 bước.

::: figure fig:cgm-superlinear {fig=c3-cgm-superlinear width=0.85}
CG trên một ma trận đường chéo với các trị riêng 1, 2, 4 và 397 điểm trong $[10, 1000]$. Dấu tại $k = 68$ là bước mà ở đó ba giá trị Ritz nhỏ nhất nằm trong phạm vi 1 phần trăm của 1, 2 và 4. Các đường đứt nét có độ dốc của $\sigma$ với $\kappa = 1000$ và với $\kappa = 100$.
:::

::: check chk:cgm-superlinear
1. Vì sao một giá trị ngoại lai lớn tốn một bước mà không nhiều hơn?
2. Tìm thừa số của một giá trị ngoại lai nhỏ $\lambda_1 = 0.1$ khi các trị riêng khác nằm trong $[1, 10]$.
3. Vì sao các trị riêng nhỏ nhất, chứ không phải lớn nhất, quyết định sự tăng tốc trên bài toán mẫu?
:::
