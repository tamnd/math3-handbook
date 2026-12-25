---
title: "Vectơ cho các tập hợp"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/02-ldim-oddtown.md
source_hash: "4370a400"
translator: agent
reviewed_by: ""
---

## Thị trấn lẻ

Với một tập $S \subseteq [n]$ và một trường $F$, *vectơ liên thuộc* $v_S \in F^n$ có thành phần 1 ở các vị trí $i \in S$ và thành phần 0 ở các vị trí khác. Ta viết $x \cdot y = x_1 y_1 + \dots + x_n y_n$ cho tích vô hướng trên $F^n$. Khi đó

$$ v_S \cdot v_T = \lvert S \cap T \rvert \quad \text{và} \quad v_S \cdot v_S = \lvert S \rvert, $$ {#eq:ldim-product}

trong đó các số nguyên ở vế phải được hiểu trong $F$. Với $F = \mathbb{F}_2$, chúng được hiểu modulo 2.

Một thị trấn mà mỗi câu lạc bộ có một số lẻ thành viên và hai câu lạc bộ khác nhau bất kỳ có một số chẵn thành viên chung được gọi là một **thị trấn lẻ** (Oddtown).

::: theorem thm:ldim-oddtown (Thị trấn lẻ)
Cho $S_1, \dots, S_m$ là các tập con của $[n]$. Giả sử mỗi số $\lvert S_i \rvert$ là lẻ và $\lvert S_i \cap S_j \rvert$ là chẵn với mọi $i \ne j$. Khi đó $m \le n$.
:::

::: proof
Gọi $v_i \in \mathbb{F}_2^n$ là vectơ liên thuộc của $S_i$. Theo @eq:ldim-product, ta có $v_i \cdot v_i = 1$, và $v_i \cdot v_j = 0$ với $i \ne j$. Giả sử $c_1 v_1 + \dots + c_m v_m = 0$ với $c_i \in \mathbb{F}_2$. Lấy tích vô hướng của hai vế với $v_j$. Mọi số hạng trừ một số hạng đều bằng 0, và ta được $c_j = 0$. Điều này đúng với mỗi $j$, nên $v_1, \dots, v_m$ độc lập tuyến tính. Theo @thm:exchange, một không gian $n$ chiều có không quá $n$ vectơ độc lập, nên $m \le n$.
:::

Trong định lý, không cần nói rằng các tập khác nhau: nếu $S_i = S_j$ với $i \ne j$, thì $\lvert S_i \cap S_j \rvert = \lvert S_i \rvert$ là số lẻ. Cận này đạt được với mỗi $n$ nhờ các tập $\{1\}, \dots, \{n\}$. Với $n$ chẵn, cận còn đạt được nhờ $n$ tập có $n - 1$ phần tử, như trong @fig:ldim-opening. Trong A1, đây là một bài tập (@exr:oddtown), lấy từ bài giảng của Babai và Frankl [@babai1992]. Ở đây, định lý này là khuôn mẫu cho cả chương: luật làm cho ma trận của mọi tích trở thành một ma trận đường chéo không có số 0 trên đường chéo.

## Thị trấn chẵn

Nếu mọi kích thước cũng chẵn, thì các vectơ có thể phụ thuộc, và cận $n$ không còn đúng. Tích vô hướng vẫn giúp được, nhưng theo một cách khác.

::: theorem thm:ldim-eventown (Thị trấn chẵn)
Cho $\mathcal{F}$ là một họ các tập con khác nhau của $[n]$ sao cho $\lvert S \rvert$ chẵn với mỗi $S \in \mathcal{F}$, và $\lvert S \cap T \rvert$ chẵn với mọi $S, T \in \mathcal{F}$. Khi đó $\lvert \mathcal{F} \rvert \le 2^{\lfloor n/2 \rfloor}$, và cận này đạt được với mỗi $n \ge 1$.
:::

::: proof
Gọi $U$ là không gian con của $\mathbb{F}_2^n$ sinh bởi các vectơ $v_S$ với $S \in \mathcal{F}$, và gọi $d$ là số chiều của $U$. Tích của hai vectơ bất kỳ trong số này bằng 0. Tích này tuyến tính theo từng nhân tử, nên $x \cdot y = 0$ với mọi $x, y \in U$.

Gọi $U^{\perp}$ là tập mọi $y \in \mathbb{F}_2^n$ sao cho $x \cdot y = 0$ với mọi $x \in U$. Đây là tập nghiệm của $d$ phương trình $b_i \cdot y = 0$, với $b_1, \dots, b_d$ là một cơ sở của $U$. Ma trận có các hàng $b_i$ có hạng $d$, nên theo @thm:rank-nullity-maps, không gian $U^{\perp}$ có số chiều $n - d$. Vì $U \subseteq U^{\perp}$, ta có $d \le n - d$, tức là $d \le \lfloor n/2 \rfloor$. Không gian $U$ có $2^d$ phần tử, và các tập khác nhau có các vectơ khác nhau. Vậy $\lvert \mathcal{F} \rvert \le 2^{\lfloor n/2 \rfloor}$.

Để chứng minh khẳng định cuối, hãy lấy các cặp $\{1, 2\}, \{3, 4\}, \dots$, tức là $\lfloor n/2 \rfloor$ cặp rời nhau trong $[n]$. Các hợp của những cặp này, kể cả hợp rỗng, là $2^{\lfloor n/2 \rfloor}$ tập có kích thước chẵn và giao chẵn.
:::

Trên $\mathbb{R}$, một không gian con và phần bù trực giao của nó chỉ có chung vectơ không. Trên $\mathbb{F}_2$, một không gian con có thể nằm trong $U^{\perp}$, như trong chứng minh này. Những không gian con như vậy là các mã tự trực giao của lý thuyết mã.

::: pitfall pit:ldim-empty (Câu lạc bộ rỗng)
Tập rỗng có kích thước chẵn, nên nó được tính trong @thm:ldim-eventown. Nếu một câu lạc bộ phải có thành viên, thì cận là $2^{\lfloor n/2 \rfloor} - 1$. Với $n = 1$, họ chỉ chứa tập rỗng, và định lý cho đúng giá trị $2^0 = 1$. Trong @thm:ldim-oddtown, tập rỗng không bao giờ xuất hiện, vì 0 không phải là số lẻ.
:::

## Cùng một số thành viên chung

Luật tiếp theo cố định số thành viên chung của hai câu lạc bộ, và không nói gì về các kích thước. Bây giờ tính chẵn lẻ không giúp được gì. Ta làm việc trên $\mathbb{R}$ và dùng tính chất rằng tổng các bình phương không âm.

::: theorem thm:ldim-fisher (Bất đẳng thức Fisher không đều)
Cho $n \ge 1$ và $\lambda \ge 1$, và cho $S_1, \dots, S_m$ là các tập con khác nhau của $[n]$ sao cho $\lvert S_i \cap S_j \rvert = \lambda$ với mọi $i \ne j$. Khi đó $m \le n$.
:::

Đây là **bất đẳng thức Fisher không đều**. Fisher chứng minh nó cho các thiết kế khối, trong đó mọi tập có cùng kích thước [@fisher1940]. Majumdar chứng minh nó cho các tập có kích thước bất kỳ [@majumdar1953].

::: proof
Với $m = 1$ thì không có gì phải chứng minh, nên ta xét $m \ge 2$. Mỗi tập $S_i$ chứa giao của nó với một tập khác, nên $\lvert S_i \rvert \ge \lambda$.

Trước hết, giả sử có một tập có đúng $\lambda$ phần tử, chẳng hạn $\lvert S_1 \rvert = \lambda$. Khi đó $S_1 \subseteq S_i$ với mỗi $i$. Với $i \ge 2$, đặt $R_i = S_i \setminus S_1$. Tập này khác rỗng, vì $S_i \ne S_1$. Với $2 \le i < j$, các tập $S_i$ và $S_j$ chỉ có chung $\lambda$ phần tử của $S_1$, nên $R_i$ và $R_j$ rời nhau. Vậy $m - 1$ tập $R_i$ cần $m - 1$ phần tử khác nhau ở ngoài $S_1$, và $m - 1 \le n - \lambda \le n - 1$.

Bây giờ giả sử $\lvert S_i \rvert > \lambda$ với mọi $i$. Gọi $v_i \in \mathbb{R}^n$ là vectơ liên thuộc của $S_i$, và đặt $d_i = \lvert S_i \rvert - \lambda > 0$. Giả sử $c_1 v_1 + \dots + c_m v_m = 0$ với các số thực $c_i$. Theo @eq:ldim-product,

$$ 0 = \Bigl( \sum_i c_i v_i \Bigr) \cdot \Bigl( \sum_i c_i v_i \Bigr) = \lambda \sum_{i \ne j} c_i c_j + \sum_i \lvert S_i \rvert c_i^2 = \lambda \Bigl( \sum_i c_i \Bigr)^2 + \sum_i d_i c_i^2 . $$ {#eq:ldim-fisher}

Cả hai số hạng ở vế phải đều không âm. Vậy cả hai bằng 0, và vì mọi $d_i$ đều dương nên mọi $c_i$ bằng 0. Các vectơ độc lập, và $m \le n$.
:::

Chứng minh này cho thấy ma trận $\lambda J + D$ là xác định dương. Ở đây $J$ là ma trận có mọi phần tử bằng 1, và $D$ là ma trận đường chéo gồm các số $d_i$. @fig:ldim-fisher cho thấy một họ với $m = n = 5$ và $\lambda = 1$.

::: figure fig:ldim-fisher {fig=d7-ldim-fisher width=1}
Bên trái: năm tập trong $[5]$, gồm một tập lớn $\{1, 2, 3, 4\}$ và bốn cặp $\{i, 5\}$. Hai tập bất kỳ trong số đó có đúng một phần tử chung. Ở giữa: bảng $A$ có một hàng cho mỗi tập. Bên phải: tích $A A^{\mathsf T}$. Các kích thước $4, 2, 2, 2, 2$ nằm trên đường chéo, và mọi phần tử khác bằng 1. Vậy $A A^{\mathsf T} = J + D$ với $D = \operatorname{diag}(3, 1, 1, 1, 1)$, và định thức của tích này là 16.
:::

::: example ex:ldim-near-pencil (Tại sao trường hợp $\lambda = 0$ lại khác)
Họ trong @fig:ldim-fisher tồn tại với mỗi $n \ge 3$: hãy lấy $[n - 1]$ và các cặp $\{i, n\}$ với $i < n$. Đó là $n$ tập với $\lambda = 1$, nên cận đạt được. Với $\lambda = 0$, các tập rời nhau. Khi đó có thể thêm tập rỗng vào $\{1\}, \dots, \{n\}$, và ta có $n + 1$ tập. Chứng minh không còn đúng ở trường hợp thứ nhất: một tập có $\lambda = 0$ phần tử là tập rỗng, và các tập rời nhau $R_i$ có thể lấp đầy cả $n$ phần tử.
:::

Định thức trong hình có thể suy ra từ @eq:ldim-fisher viết dưới một dạng khác. Với các số dương $d_i$, ta có $\det(\lambda J + D) = d_1 \cdots d_m \bigl( 1 + \lambda \sum_i 1/d_i \bigr)$. Với hình này, định thức là $3 \cdot \bigl( 1 + \frac13 + 4 \bigr) = 16$.

Định lý có một dạng hình học, mà bạn sẽ chứng minh trong @exr:ldim-lines. Hãy lấy $n$ điểm của mặt phẳng, không cùng nằm trên một đường thẳng, và mọi đường thẳng đi qua ít nhất hai điểm trong số đó. Khi đó có ít nhất $n$ đường thẳng. Chứng minh đổi vai trò của hai bên: các tập là các điểm, và các phần tử là các đường thẳng.

::: check chk:ldim-oddtown
1. Chứng minh của @thm:ldim-oddtown dùng tính lẻ của các kích thước ở chỗ nào?
2. Chín người có thể có bao nhiêu câu lạc bộ khác nhau với kích thước chẵn và giao chẵn?
3. Bảy tập trong $[7]$ có các kích thước $4, 4, 4, 4, 4, 4, 4$, và hai tập bất kỳ có 2 phần tử chung. Định thức của $A A^{\mathsf T}$ là bao nhiêu?
:::
