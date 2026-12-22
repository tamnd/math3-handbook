---
title: Không gian các ánh xạ tuyến tính
source: content/A2-advanced-linear-algebra/01-vector-spaces/06-fld-hom.md
source_hash: "3f3e4f92"
translator: agent
reviewed_by: ""
---

A1 nghiên cứu từng ánh xạ tuyến tính một. Các ánh xạ tuyến tính từ $V$ vào $W$ cũng có thể cộng với nhau và nhân với vô hướng, và khi đó chúng tự lập thành một không gian. Tính đối ngẫu ở Chương 3, các toán tử của Phần II và các tensor của Phần IV đều sống trong những không gian như vậy. Ánh xạ tuyến tính trên một trường bất kỳ được định nghĩa như trong @def:linear-map: $T(u + v) = Tu + Tv$ và $T(cv) = cTv$ với mọi vectơ $u$, $v$ và mọi vô hướng $c$ thuộc $F$.

## Hom(V, W)

::: definition def:fld-hom-space (Không gian các ánh xạ tuyến tính)
Cho $V$ và $W$ là các không gian trên $F$. Tập $\operatorname{Hom}(V, W)$ các ánh xạ tuyến tính từ $V$ vào $W$, với các phép toán
$$ (S + T)v = Sv + Tv , \qquad (cT)v = c(Tv) , $$
là **không gian các ánh xạ tuyến tính** từ $V$ vào $W$. Ta viết $\operatorname{End}(V)$ cho $\operatorname{Hom}(V, V)$, không gian các toán tử trên $V$.
:::

::: lean def:fld-hom-space
:::

Tổng và bội của các ánh xạ tuyến tính là tuyến tính, và ánh xạ không $v \mapsto 0$ là tuyến tính, nên $\operatorname{Hom}(V, W)$ là một không gian con của không gian $W^V$ gồm mọi hàm từ $V$ vào $W$. Cái tên đến từ “homomorphism” (đồng cấu), một ánh xạ giữ nguyên các phép toán. Trong $\operatorname{End}(V)$ còn có một phép nhân, phép hợp thành $ST$, và Phần II của tập sách này bàn về nó.

## Một ánh xạ được xác định tự do trên một cơ sở

A1 đã chỉ ra rằng một ánh xạ tuyến tính trên $F^n$ được xác định bởi ảnh của các vectơ cơ sở, và các ảnh này có thể chọn tùy ý (@prop:map-from-basis). Điều đó cũng đúng với mọi cơ sở.

::: theorem thm:fld-free-on-basis (Một ánh xạ tuyến tính được xác định tự do trên một cơ sở)
Cho $(v_i)_{i \in I}$ là một cơ sở của $V$, và cho $(w_i)_{i \in I}$ là một họ bất kỳ trong $W$ có cùng tập chỉ số. Có đúng một ánh xạ tuyến tính $T \colon V \to W$ với $Tv_i = w_i$ với mọi $i$.
:::

::: proof
Mỗi $v$ thuộc $V$ bằng $\sum c_i v_i$ với đúng một họ $(c_i)$ có giá hữu hạn. Định nghĩa $Tv = \sum c_i w_i$, một tổng hữu hạn. Các tọa độ của $u + v$ là tổng các tọa độ của $u$ và $v$, và các tọa độ của $cv$ bằng $c$ nhân các tọa độ của $v$, nên $T$ tuyến tính. Nó gửi $v_i$, có tọa độ bằng 1 tại $i$ và bằng 0 ở mọi chỗ khác, thành $w_i$. Nếu $S$ tuyến tính với $Sv_i = w_i$ với mọi $i$ thì $Sv = \sum c_i Sv_i = \sum c_i w_i = Tv$ do tính tuyến tính, nên $S = T$.
:::

::: lean thm:fld-free-on-basis
:::

Nói cách khác, ánh xạ $T \mapsto (Tv_i)_{i \in I}$ là một đẳng cấu từ $\operatorname{Hom}(V, W)$ lên không gian $W^I$ gồm mọi họ trong $W$ được đánh chỉ số bởi $I$. Các họ này không cần có giá hữu hạn. Đây là nguồn gốc của một sự bất đối xứng mà Chương 3 gặp phải: một cơ sở của $V$ cho một cơ sở của $\operatorname{Hom}(V, F)$ chỉ khi $V$ hữu hạn chiều.

::: example ex:fld-hom-polynomials (Ánh xạ tuyến tính trên các đa thức)
Một ánh xạ tuyến tính $T \colon F[x] \to F$ được xác định bởi các số $a_k = T(x^k)$, và các số này có thể là một dãy bất kỳ. Dãy $a_k = 1$ với mọi $k$ cho ánh xạ $p \mapsto p(1)$, giá trị tại 1. Dãy $a_k = k$ cho $p \mapsto p'(1)$. Vậy $\operatorname{Hom}(F[x], F)$ là một bản sao của $F^{\mathbb{N}}$, trong khi $F[x]$ là một bản sao của $F^{(\mathbb{N})}$, và hai không gian này không giống nhau.
:::

## Số chiều của Hom(V, W)

Trong trường hợp hữu hạn chiều, các ma trận của A1 cho $\operatorname{Hom}(V, W)$ các tọa độ. Cố định một cơ sở $v_1, \dots, v_n$ của $V$ và một cơ sở $w_1, \dots, w_m$ của $W$. Ma trận của $T$ có cột $j$ là các tọa độ của $Tv_j$. Ánh xạ gửi $T$ thành ma trận của nó là tuyến tính, vì các tọa độ của $(S + T)v_j$ là tổng các tọa độ. Theo @thm:fld-free-on-basis, nó là đơn ánh và toàn ánh, vì các cột có thể chọn tùy ý. Vậy nó là một đẳng cấu từ $\operatorname{Hom}(V, W)$ lên $F^{m \times n}$.

::: proposition prop:fld-dim-hom (Số chiều của không gian các ánh xạ tuyến tính)
Nếu $V$ và $W$ hữu hạn chiều thì $\dim \operatorname{Hom}(V, W) = \dim V \cdot \dim W$. Một cơ sở được cho bởi các ánh xạ $E_{ij}$, với $1 \le i \le m$ và $1 \le j \le n$, sao cho $E_{ij} v_j = w_i$ và $E_{ij} v_k = 0$ với $k \neq j$.
:::

::: proof
Đẳng cấu lên $F^{m \times n}$ gửi $E_{ij}$ thành ma trận có 1 tại vị trí $(i, j)$ và 0 ở mọi chỗ khác. $mn$ ma trận này lập thành một cơ sở của $F^{m \times n}$: ma trận $A$ là tổ hợp $\sum_{i, j} a_{ij}E_{ij}$, và tổ hợp này bằng không chỉ khi mọi $a_{ij}$ bằng không. Một đẳng cấu biến một cơ sở thành một cơ sở.
:::

::: lean prop:fld-dim-hom
:::

@fig:fld-hom-grid cho thấy sáu ánh xạ với $V = F^3$ và $W = F^2$. Trên một trường hữu hạn $\mathbb{F}_q$, mệnh đề này đếm các ánh xạ tuyến tính: có $q^{mn}$ ánh xạ tuyến tính từ $\mathbb{F}_q^n$ vào $\mathbb{F}_q^m$, mỗi ánh xạ ứng với một ma trận. Chẳng hạn $\mathbb{F}_2^2$ có $2^4 = 16$ toán tử, và @exr:fld-dim-hom tìm xem bao nhiêu trong số đó khả nghịch.

::: figure fig:fld-hom-grid {fig=a2-fld-hom-grid width=0.95}
Cơ sở của $\operatorname{Hom}(F^3, F^2)$. Ánh xạ $E_{ij}$ gửi vectơ cơ sở $e_j$ của $F^3$ thành vectơ cơ sở $e_i$ của $F^2$ và gửi hai vectơ cơ sở còn lại thành 0. Ma trận của nó có đúng một phần tử bằng 1. Mọi ma trận $2 \times 3$ đều là một tổ hợp của sáu ma trận này.
:::

::: pitfall pit:fld-hom-infinite (Công thức số chiều sai trong trường hợp vô hạn chiều)
Với $V$ vô hạn chiều, công thức $\dim \operatorname{Hom}(V, W) = \dim V \cdot \dim W$ là sai. Theo @ex:fld-hom-polynomials, $\operatorname{Hom}(\mathbb{Q}[x], \mathbb{Q})$ là một bản sao của $\mathbb{Q}^{\mathbb{N}}$, không gian này không có cơ sở đếm được (@prop:fld-sequences-no-countable-basis). Nhưng $\dim \mathbb{Q}[x] \cdot \dim \mathbb{Q}$ là đếm được.
:::

::: check chk:fld-hom
1. $\dim \operatorname{Hom}(\mathbb{R}^3, \mathbb{R}^4)$ bằng bao nhiêu? $\dim \operatorname{End}(\mathcal{P}_2)$ bằng bao nhiêu, trong đó $\mathcal{P}_2$ là không gian các đa thức thực có bậc không quá 2?
2. Viết ma trận $\begin{bmatrix} 1 & 2 & 0 \\ 0 & -1 & 3 \end{bmatrix}$ thành một tổ hợp của các $E_{ij}$.
3. Có ánh xạ tuyến tính $T$ nào từ $\mathbb{R}^2$ vào $\mathbb{R}$ với $T(1, 0) = 2$, $T(0, 1) = 5$ và $T(1, 1) = 6$ không?
:::
