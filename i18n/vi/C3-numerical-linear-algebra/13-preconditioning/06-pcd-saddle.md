---
title: Các hệ điểm yên ngựa
source: content/C3-numerical-linear-algebra/13-preconditioning/06-pcd-saddle.md
source_hash: "2b1f4393"
translator: agent
reviewed_by: ""
---

Các bài toán có ràng buộc dẫn tới những ma trận đối xứng nhưng không xác định. Các phương trình Stokes, các điều kiện tối ưu của một bài toán quy hoạch toàn phương và một bài toán bình phương tối thiểu có ràng buộc đều cho một **hệ điểm yên ngựa**
$$ K \begin{pmatrix} u \\ v \end{pmatrix} = \begin{pmatrix} f \\ g \end{pmatrix} , \qquad K = \begin{pmatrix} A & B^{\mathsf T} \\ B & 0 \end{pmatrix} , $$ {#eq:pcd-saddle}
với $A$ đối xứng xác định dương cấp $n$ và $B$ cỡ $m \times n$ có hạng $m < n$. Phép khử khối $K = \begin{pmatrix} I & 0 \\ B A^{-1} & I \end{pmatrix} \begin{pmatrix} A & 0 \\ 0 & -S \end{pmatrix} \begin{pmatrix} I & A^{-1} B^{\mathsf T} \\ 0 & I \end{pmatrix}$ dùng phần bù Schur $S = B A^{-1} B^{\mathsf T}$, ma trận này xác định dương. Theo luật quán tính Sylvester, $K$ có $n$ trị riêng dương và $m$ trị riêng âm. Vậy CG không áp dụng được, và phương pháp được chọn là MINRES (@def:gmr-minres).

Ví dụ của mục này có $n = 20$, $m = 8$, $A = \operatorname{tridiag}(-1, 4, -1)$ và $b_{ij} = \sin(i j)$. 28 trị riêng của $K$ nằm trong $[-2.436, 7.461]$, 8 trong số đó âm, và $\kappa(K) = 6.137$. MINRES cần 26 bước để giảm phần dư đi $10^{8}$ lần. Murphy, Golub và Wathen đã chỉ ra rằng một bộ tiền điều kiện khối đường chéo kết thúc nó sau 3 bước [@murphy2000].

::: theorem thm:pcd-saddle-three (Ba trị riêng)
Cho $K$ như trong @eq:pcd-saddle và $P = \operatorname{diag}(A, S)$ với $S = B A^{-1} B^{\mathsf T}$. Khi đó $P^{-1} K$ chéo hóa được với các trị riêng 1 bội $n - m$ và $(1 + \sqrt{5})/2$ và $(1 - \sqrt{5})/2$, mỗi trị riêng bội $m$. Vậy $q(P^{-1} K) = 0$ với $q(\lambda) = (\lambda - 1)(\lambda^{2} - \lambda - 1)$.
:::

::: proof
Cho $P^{-1} K x = \lambda x$ với $x = (u, v) \ne 0$. Khi đó $A u + B^{\mathsf T} v = \lambda A u$ và $B u = \lambda S v$, tức là
$$ (\lambda - 1) A u = B^{\mathsf T} v , \qquad B u = \lambda S v . $$ {#eq:pcd-saddle-eig}

Trường hợp $\lambda = 1$. Khi đó $B^{\mathsf T} v = 0$, nên $v = 0$, vì $B^{\mathsf T}$ có hạng cột đầy đủ. Khi đó $B u = 0$. Ngược lại, mọi $u \ne 0$ trong không gian null của $B$ cho một vectơ riêng $(u, 0)$ ứng với $\lambda = 1$. Không gian null đó có số chiều $n - m$.

Trường hợp $\lambda \ne 1$. Khi đó $u = A^{-1} B^{\mathsf T} v / (\lambda - 1)$, nên $v \ne 0$, và phương trình thứ hai trở thành $S v / (\lambda - 1) = \lambda S v$. Vì $S$ khả nghịch, $\lambda (\lambda - 1) = 1$, nên $\lambda = (1 \pm \sqrt{5})/2$. Ngược lại, với mỗi nghiệm $\lambda$ và mỗi $v \ne 0$, cặp $(A^{-1} B^{\mathsf T} v / (\lambda - 1), v)$ là nghiệm của @eq:pcd-saddle-eig. Một cơ sở của $\mathbb{R}^{m}$ cho $v$ cho $m$ vectơ riêng độc lập với mỗi nghiệm.

Các vectơ riêng ứng với các trị riêng phân biệt thì độc lập, nên ta có $(n - m) + 2m = n + m$ vectơ riêng độc lập, và $P^{-1} K$ chéo hóa được. Khi đó $q(P^{-1} K) = 0$, vì $q$ triệt tiêu tại mọi trị riêng.
:::

::: lean thm:pcd-saddle-three
:::

MINRES cần một ma trận đối xứng. Phân tích $P = C C^{\mathsf T}$ với $C = \operatorname{diag}(L_A, L_S)$ từ các nhân tử Cholesky của $A$ và $S$, và đặt $H = C^{-1} K C^{-\mathsf T}$. Nó đối xứng và đồng dạng với $P^{-1} K$, nên $q(H) = 0$. Vì $q(0) = 1$, đa thức $q$ được phép dùng trong cận phần dư của MINRES. Vậy phần dư bằng không sau 3 bước, theo @prop:gmr-finite. @fig:pcd-saddle cho thấy ba trị riêng. Trong @fig:pcd-saddle-minres, các phần dư của MINRES trên $H$ là 1, 0.6039, 0.4611 và sau đó dưới $10^{-14}$.

::: algorithm alg:pcd-saddle (Bộ tiền điều kiện khối đường chéo với MINRES)
1. phân tích $A = L_A L_A^{\mathsf T}$, lập $S = B A^{-1} B^{\mathsf T}$, phân tích $S = L_S L_S^{\mathsf T}$
2. $C \leftarrow \operatorname{diag}(L_A, L_S)$
3. chạy @alg:gmr-minres trên $H y = C^{-1} (f, g)$ với $H = C^{-1} K C^{-\mathsf T}$, áp dụng $C^{-1}$ và $C^{-\mathsf T}$ bằng các lần giải tam giác
4. trả về $(u, v) = C^{-\mathsf T} y$
:::

::: figure fig:pcd-saddle {fig=c3-pcd-saddle width=0.85}
Các trị riêng của ma trận điểm yên ngựa $K$ (trên, 28 giá trị trong $[-2.436, 7.461]$, 8 giá trị âm) và của $P^{-1} K$ (dưới). Tập thứ hai gồm $(1 - \sqrt{5})/2$ tám lần, 1 mười hai lần và $(1 + \sqrt{5})/2$ tám lần, chính xác đến $10^{-12}$.
:::

Định lý mô tả một trường hợp lý tưởng. Việc lập $S$ tốn ngang với việc giải hệ. Trong thực hành, người ta thay $A$ và $S$ bằng các ma trận tương đương phổ $\hat{A}$ và $\hat{S}$ rẻ khi áp dụng. Với các phương trình Stokes, $\hat{A}$ là một chu trình đa lưới cho toán tử Laplace và $\hat{S}$ là đường chéo của ma trận khối lượng áp suất. Khi đó các trị riêng của $\hat{P}^{-1} K$ nằm trong $[-a, -b] \cup [c, d]$ với $a, b, c, d > 0$ không phụ thuộc vào $h$, và gần ba điểm kia khi $\hat{A}$ và $\hat{S}$ gần $A$ và $S$. Như trong @prop:gmr-minres-intervals, số bước MINRES khi đó bị chặn độc lập với $h$ [@benzigolubliesen2005].

::: figure fig:pcd-saddle-minres {fig=c3-pcd-saddle-minres width=0.85}
Các phần dư MINRES cho hệ điểm yên ngựa: trên $K$ (26 bước để đạt $10^{-8}$) và trên $H = C^{-1} K C^{-\mathsf T}$ với bộ tiền điều kiện khối đường chéo (1, 0.6039, 0.4611, rồi dưới $10^{-14}$ ở bước 3).
:::

::: check chk:pcd-saddle
1. $K$ có bao nhiêu trị riêng âm, và vì sao?
2. Từ ba trị riêng, $\kappa(H)$ bằng bao nhiêu?
3. Vì sao trong thực hành phương pháp không lập $S = B A^{-1} B^{\mathsf T}$?
:::
