---
title: "Nghiệm trong W²ᵖ"
source: content/N11-elliptic-equations/07-lp-estimates/06-ecz-solvability.md
source_hash: "f5111cd9"
translator: agent
reviewed_by: ""
---

## Sự tồn tại và tính duy nhất

Ước lượng của @sec:ecz-variable và lý thuyết trơn của Chương 4 cho ta nghiệm với mọi vế phải trong $L^p(U)$. Vế phải không nhất thiết bị chặn, và với $p < 2$ nó không nhất thiết thuộc $L^2$. Khi đó có thể không có năng lượng nào để cực tiểu hóa. Nghiệm xuất hiện như giới hạn của các nghiệm trơn.

::: theorem thm:ecz-solvability (Bài toán Dirichlet trong $W^{2,p}$)
Cho $U$ bị chặn với biên thuộc lớp $C^\infty$, và cho $1 < p < \infty$.

1. Với mỗi $f \in L^p(U)$, tồn tại đúng một $u \in W^{2,p}(U) \cap W_0^{1,p}(U)$ với $-\Delta u = f$ hầu khắp nơi trong $U$. Nghiệm này thỏa mãn
$$ \lVert u \rVert_{W^{2,p}(U)} \le C \, \lVert f \rVert_{L^p(U)} , $$ {#eq:ecz-solvability}
trong đó $C$ chỉ phụ thuộc vào $U$ và $p$.
2. Nếu $w \in H_0^1(U)$ thỏa mãn $\int_U \nabla w \cdot \nabla \varphi \, dx = \int_U f \varphi \, dx$ với mọi $\varphi \in C_c^\infty(U)$, thì $w$ là hàm $u$ này.
:::

::: proof
*Các hàm thử.* Cho $\varphi \in C_c^\infty(U)$. Theo @cor:edq-classical, tồn tại $\eta \in C^\infty(\bar U)$ với $-\Delta \eta = \varphi$ trong $U$ và $\eta = 0$ trên $\partial U$. Ta chứng tỏ rằng với $u$ và $w$ như trong định lý,
$$ \int_U u \, \varphi \, dx = \int_U f \eta \, dx = \int_U w \, \varphi \, dx . $$ {#eq:ecz-duality}
Với $u$, dùng @cor:esb-green hai lần. Các tích phân trên $\partial U$ bằng $0$, vì $u$ và $\eta$ có vết $0$. Với $w$ ta có $\int_U w \varphi \, dx = \int_U \nabla w \cdot \nabla \eta \, dx$. Các hàm $(\eta - \frac1k)_+ - (\eta + \frac1k)_-$ có giá compact. Chúng hội tụ về $\eta$ trong $H^1(U)$ và hội tụ đều. Sau khi làm trơn, chúng thuộc $C_c^\infty(U)$, nên phương trình của $w$ đúng khi lấy $\eta$ làm hàm thử.

*Tính duy nhất và phần 2.* Theo @eq:ecz-duality, các tích phân $\int_U u \varphi \, dx$ chỉ phụ thuộc vào $f$. Vậy hai nghiệm bằng nhau, và $w = u$ nếu $u$ tồn tại.

*Sự tồn tại.* Do tính duy nhất với $f = 0$ và @cor:ecz-uniqueness, ta có @eq:ecz-solvability với mọi $u$ trong không gian này. Lấy $f_k \in C_c^\infty(U)$ với $f_k \to f$ trong $L^p(U)$, và gọi $u_k \in C^\infty(\bar U)$ là các nghiệm ứng với $f_k$ theo @cor:edq-classical. Theo @eq:ecz-solvability cho $u_k - u_l$, chúng là một dãy Cauchy trong $W^{2,p}(U)$. Giới hạn $u$ thuộc $W^{2,p}(U) \cap W_0^{1,p}(U)$ và thỏa mãn $-\Delta u = f$.
:::

Vậy $-\Delta$ là một đẳng cấu từ $W^{2,p}(U) \cap W_0^{1,p}(U)$ lên $L^p(U)$. Với các giá trị biên $G \in W^{2,p}(U)$, hãy giải phương trình cho $u - G$ với vế phải $f + \Delta G$.

Tính duy nhất với $p < 2$ không phải là điều hiển nhiên. Một nghiệm không thuộc $H_0^1(U)$ có thể nằm ngoài tầm của lập luận năng lượng.

## Leo lên

Cùng với các phép nhúng của Chương 2, định lý này biến tính khả tích của $f$ thành tính chính quy của $u$. Với $p < \frac n2$, nghiệm thuộc $L^q$ với $\frac1q = \frac1p - \frac2n$. Với $p > n$, nghiệm thuộc lớp $C^{1,\gamma}$ trên $\bar U$ với $\gamma = 1 - \frac np$, theo @thm:esm-embedding (@exr:ecz-gradient-continuous).

::: example ex:ecz-climb (Một phương trình bậc ba trong không gian ba chiều)
Cho $U \subset \mathbb{R}^3$ như trong định lý, và cho $u \in H_0^1(U)$ là một nghiệm yếu của $-\Delta u = u^3$. Theo @thm:esm-sobolev, $u \in L^6(U)$, nên vế phải thuộc $L^2$ và $u \in W^{2,2}(U)$. Không gian này nằm trong $C(\bar U)$, vì $2 > \frac n2$. Vậy $u^3$ bị chặn và $u \in W^{2,p}(U)$ với mọi $p < \infty$. Khi đó $u \in C^{1,\gamma}(\bar U)$ với mọi $\gamma < 1$, và $u^3$ cũng thuộc lớp này. Theo @thm:esc-solvability, tồn tại $v \in C^{2,\gamma}(\bar U)$ với $-\Delta v = u^3$ trong $U$ và $v = 0$ trên $\partial U$. Do tính duy nhất trong @thm:ecz-solvability, $v = u$. Bây giờ ta có thể dùng @thm:esc-higher lặp đi lặp lại, nên $u \in C^\infty(\bar U)$.

Với $-\Delta u = |u|^{q-1} u$, cùng các bước này làm tăng tính chính quy chừng nào $q < 5$. Tại $q = 5$, bước thứ nhất cho ta $u^5 \in L^{6/5}$ và $u \in W^{2,6/5}(U) \subset L^6(U)$, và ta không thu được gì.
:::

::: example ex:ecz-corner (Một góc thì không trơn)
Lấy $U$ là hình quạt $\{ 0 < r < 1, \ 0 < \theta < \beta \}$ trong mặt phẳng, với $\pi < \beta < 2\pi$. Hàm $u = r^{\pi/\beta} \sin \frac{\pi\theta}{\beta}$ điều hòa, bằng $0$ trên cả hai cạnh thẳng, và $|D^2 u|$ có độ lớn $r^{\pi/\beta - 2}$. Vậy $D^2 u \in L^p$ ở gần $0$ khi và chỉ khi $p < \frac{2}{2 - \pi/\beta}$. Số này nhỏ hơn $2$. Với $\beta = \frac{3\pi}{2}$, nó là $\frac32$. Sau khi nhân với một hàm cắt, ta có một vế phải thuộc $C^\infty$ và một nghiệm không thuộc $W^{2,3/2}(U)$. Định lý cần một biên có độ trơn nào đó.
:::

::: check chk:ecz-solvability
1. Lấy $U = B_1 \subset \mathbb{R}^3$ và $f = |x|^{-2}$. Với những $p$ nào thì $f \in L^p(U)$? Hãy tìm $u$.
2. Vì sao có thể ước lượng các đạo hàm cấp hai trong @ex:ecz-corner bằng @thm:ecz-interior ở xa $0$ và xa các cạnh?
3. Trong @ex:ecz-climb, xét $-\Delta u = |u|^{q-1}u$ với $q = 4$. Không gian nào chứa $u$ sau bước thứ nhất?
:::
