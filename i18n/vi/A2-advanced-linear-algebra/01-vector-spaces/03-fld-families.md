---
title: Họ, tính độc lập tuyến tính và cơ sở
source: content/A2-advanced-linear-algebra/01-vector-spaces/03-fld-families.md
source_hash: "698c4d2b"
translator: agent
reviewed_by: ""
---

Trong A1, một cơ sở là một danh sách hữu hạn. Không gian $F[x]$ không có cơ sở hữu hạn: $n$ đa thức có bậc không vượt quá một số $d$ nào đó, và các tổ hợp của chúng không chứa $x^{d + 1}$. Cơ sở tự nhiên của nó là danh sách vô hạn $1, x, x^2, \dots$. Để nói về những cơ sở như vậy, ta thay danh sách bằng các họ được đánh chỉ số bởi một tập bất kỳ, và ta giữ cho các tổng là hữu hạn.

## Họ và tổ hợp hữu hạn

Một họ $(v_i)_{i \in I}$ các vectơ là một hàm từ một tập chỉ số $I$ vào $V$, tức là một [[indexed-family>|họ được đánh chỉ số]] theo nghĩa của F1, Mục 4.5. Tập $I$ có thể hữu hạn, như $\{1, \dots, n\}$ với một danh sách, hoặc vô hạn, như $\mathbb{N}$ hay $\mathbb{R}$. Một họ có thể lặp lại một vectơ: cho phép $v_1 = v_2$, và điều đó có ý nghĩa, như ta sẽ thấy.

Một không gian không có tổng vô hạn, vì nó không có khái niệm giới hạn. Do đó một tổ hợp của một họ chỉ được dùng hữu hạn vectơ của họ. Một họ vô hướng $(c_i)_{i \in I}$ có [giá hữu hạn]{.idx} khi $c_i \neq 0$ chỉ với hữu hạn chỉ số $i$. Với một họ như vậy, tổng
$$ \sum_{i \in I} c_i v_i $$
có nghĩa là tổng hữu hạn lấy trên các $i$ có $c_i \neq 0$, và nó là một [tổ hợp tuyến tính]{.idx} của họ. Bao tuyến tính của họ là tập mọi tổ hợp tuyến tính của nó. Đó là không gian con nhỏ nhất chứa mọi $v_i$, theo chứng minh của A1 áp dụng mỗi lần cho một tập chỉ số hữu hạn.

::: definition def:fld-family-independent (Họ độc lập tuyến tính)
Một họ $(v_i)_{i \in I}$ trong $V$ là một **họ độc lập tuyến tính** khi họ $(c_i)_{i \in I}$ có giá hữu hạn duy nhất với $\sum_{i \in I} c_i v_i = 0$ là họ không, $c_i = 0$ với mọi $i$. Trong trường hợp ngược lại, họ là phụ thuộc tuyến tính.
:::

::: lean def:fld-family-independent
:::

Vậy một họ độc lập tuyến tính khi và chỉ khi mỗi phần hữu hạn của nó độc lập tuyến tính theo nghĩa của @def:linearly-independent. Một họ với $v_1 = v_2$ là phụ thuộc tuyến tính, vì $1 \cdot v_1 + (-1) v_2 = 0$, trong khi tập $\{v_1, v_2\}$ chỉ có một phần tử. Đó là lý do ta làm việc với họ: một danh sách vectơ đếm các vectơ của nó kể cả các lần lặp lại, và một họ cũng vậy. Một tập vectơ là độc lập tuyến tính khi họ được đánh chỉ số bởi chính tập đó, $(v)_{v \in S}$, là độc lập tuyến tính.

::: definition def:fld-basis-family (Cơ sở)
Một cơ sở của $V$ là một họ độc lập tuyến tính $(v_i)_{i \in I}$ có bao tuyến tính là $V$.
:::

::: lean def:fld-basis-family
:::

Với $I$ hữu hạn, đây là @def:basis của A1. Cũng như ở đó, mỗi vectơ $v$ là tổ hợp của một cơ sở theo đúng một cách: nếu $\sum c_i v_i = \sum d_i v_i$ thì tổ hợp hữu hạn $\sum (c_i - d_i) v_i$ bằng không, nên $c_i = d_i$ với mọi $i$. Họ $(c_i)$ là họ các tọa độ của $v$, và nó có giá hữu hạn.

## Cơ sở của không gian đa thức và giới hạn của nó

Các đơn thức $(x^k)_{k \in \mathbb{N}}$ lập thành một cơ sở của $F[x]$. Chúng sinh ra nó, vì mỗi đa thức là một tổ hợp hữu hạn $a_0 + a_1x + \dots + a_nx^n$. Chúng độc lập tuyến tính, vì một tổ hợp có giá hữu hạn là một đa thức, và nó là đa thức không chỉ khi mọi hệ số của nó bằng không. @fig:fld-polynomial-basis (a) vẽ các tọa độ của một đa thức: chỉ có hữu hạn cột khác không.

::: figure fig:fld-polynomial-basis {fig=a2-fld-polynomial-basis width=0.95}
Giá hữu hạn. (a) Đa thức $3 - x + 2x^4$ có các tọa độ $3, -1, 0, 0, 2, 0, \dots$ trong cơ sở $1, x, x^2, \dots$; chỉ ba trong số đó khác không. (b) Dãy $(1, 1, 1, \dots)$ có giá trị 1 tại mọi vị trí. Nó không phải là một tổ hợp hữu hạn của các dãy $e_k$, mỗi dãy chỉ có một số 1 tại vị trí $k$.
:::

Không gian các dãy $F^{\mathbb{N}}$ trông rất giống $F[x]$, nhưng sự tương tự này đổ vỡ. Gọi $e_k$ là dãy có $1$ tại vị trí $k$ và 0 ở mọi chỗ khác. Họ $(e_k)_{k \in \mathbb{N}}$ độc lập tuyến tính. Một tổ hợp hữu hạn của các $e_k$ bằng không kể từ một vị trí nào đó trở đi. Vậy dãy $(1, 1, 1, \dots)$ ở @fig:fld-polynomial-basis (b) không nằm trong bao tuyến tính, và các $e_k$ không phải là một cơ sở của $F^{\mathbb{N}}$. Thật ra $F^{\mathbb{N}}$ hoàn toàn không có cơ sở đếm được. Với một trường đếm được, ta có thể chứng minh điều này ngay bây giờ bằng phép đếm của F1.

::: proposition prop:fld-sequences-no-countable-basis (Không gian các dãy không có cơ sở đếm được)
Cho $F$ là một trường đếm được, như $\mathbb{Q}$ hay $\mathbb{F}_p$. Khi đó không gian $F^{\mathbb{N}}$ không có cơ sở hữu hạn hay đếm được.
:::

::: proof
Giả sử $(v_k)_{k \in \mathbb{N}}$ sinh ra $F^{\mathbb{N}}$; một họ hữu hạn là trường hợp chỉ có hữu hạn $v_k$ khác không. Với mỗi $n$, các tổ hợp $c_0v_0 + \dots + c_nv_n$ là ảnh của $F^{n + 1}$, một tập đếm được theo @prop:card-product-countable. Bao tuyến tính là hợp theo $n$ của các tập đếm được này, nên nó đếm được, cũng theo @prop:card-countable-union. Nhưng $F^{\mathbb{N}}$ không đếm được: nó chứa các dãy gồm các số 0 và 1, mà tập các dãy này không đếm được theo lập luận đường chéo của Cantor (@thm:cantor-diagonal). Vậy các $v_k$ không sinh ra cả không gian.
:::

::: lean prop:fld-sequences-no-countable-basis
:::

Kết quả này đúng trên mọi trường. Chứng minh tổng quát, của Erdős và Kaplansky, chỉ ra rằng số chiều của $F^{\mathbb{N}}$ bằng chính lực lượng của $F^{\mathbb{N}}$. Chương 3 gặp lại không gian này, như là không gian đối ngẫu của $F[x]$, và khoảng cách giữa $F[x]$ và $F^{\mathbb{N}}$ chính là khoảng cách giữa một không gian và không gian đối ngẫu của nó.

## Tọa độ

Một cơ sở $(v_i)_{i \in I}$ cho mỗi vectơ một họ tọa độ. Gọi $F^{(I)}$ là tập các họ $(c_i)_{i \in I}$ có giá hữu hạn. Nó là một không gian con của $F^I$. Ánh xạ gửi $(c_i)$ thành $\sum c_i v_i$ là ánh xạ tuyến tính từ $F^{(I)}$ vào $V$. Nó là toàn ánh vì họ là một hệ sinh, và là đơn ánh vì họ độc lập tuyến tính. Vậy nó là một đẳng cấu (@def:isomorphism), và mọi không gian có một cơ sở được đánh chỉ số bởi $I$ đều là một bản sao của $F^{(I)}$. Với $I = \{1, \dots, n\}$, $F^{(I)}$ là $F^n$, và đây là ánh xạ tọa độ của A1.

::: example ex:fld-polynomials-as-sequences (Đa thức như các dãy có giá hữu hạn)
Với $I = \mathbb{N}$, không gian $F^{(\mathbb{N})}$ là tập các dãy bằng không kể từ một vị trí nào đó trở đi. Ánh xạ tọa độ của cơ sở $(x^k)$ gửi $a_0 + a_1x + \dots + a_nx^n$ thành $(a_0, a_1, \dots, a_n, 0, 0, \dots)$. Vậy $F[x]$ là $F^{(\mathbb{N})}$, một không gian con thực sự của $F^{\mathbb{N}}$.
:::

::: check chk:fld-families
1. Họ $(v_1, v_2, v_3) = ((1, 0), (0, 1), (1, 0))$ trong $\mathbb{R}^2$ có độc lập tuyến tính không? Tập $\{v_1, v_2, v_3\}$ thì sao?
2. Chứng minh rằng các đa thức $1$, $1 + x$, $1 + x + x^2$, $\dots$, $1 + x + \dots + x^k$, $\dots$ lập thành một cơ sở của $F[x]$.
3. Dãy $(1, 0, 1, 0, 1, 0, \dots)$ có nằm trong bao tuyến tính của các $e_k$ không?
:::
