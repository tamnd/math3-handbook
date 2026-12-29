---
title: "Các giá trị chân lý của những thế giới nhỏ"
source: content/F10-topos-theory/01-presheaf-categories/05-pshf-omega-examples.md
source_hash: "fc540ee5"
translator: agent
reviewed_by: ""
---

Với một phạm trù nhỏ các giai đoạn, $\Omega$ dễ tính. Hãy liệt kê các sàng trên mỗi vật, rồi kéo lùi chúng theo mỗi mũi tên. Mục này làm điều đó cho các ví dụ xuyên suốt. Trong mỗi trường hợp các sàng có một ý nghĩa đơn giản.

## Xích

Theo @ex:pshf-sieves, giai đoạn $c$ của xích $[n]$ có $c + 2$ sàng $\{0, \dots, k - 1\}$ với $0 \le k \le c + 1$. Vậy các giai đoạn có $2, 3, \dots, n + 1$ giá trị chân lý. Hãy đọc các giai đoạn là các ngày, với giai đoạn $n - 1$ là ngày đầu tiên. Cho $x$ là một phần tử tại giai đoạn $c$ và cho $A$ là một tiền bó con. Sàng $\chi_A(x) = \{0, \dots, k - 1\}$ nói rằng $x$ nằm trong $A$ từ giai đoạn $k - 1$ trở đi, và không nằm trong $A$ trước đó. Vậy các giá trị chân lý tại một ngày là “từ ngày $j$ trở đi”, với mỗi ngày $j$ không sớm hơn ngày ấy, và “không bao giờ”. Tại ngày cuối cùng chỉ còn “bây giờ” và “không bao giờ”.

Phép hạn chế chuyển một giá trị chân lý sang một ngày muộn hơn. Nó giữ nguyên “từ ngày $j$ trở đi” khi ngày mới sớm hơn $j$. Khi ngày mới là $j$ hoặc muộn hơn, nó cho “bây giờ”.

## Nhóm và vị nhóm

Một nhóm $G$ chỉ có hai sàng $\varnothing$ và $G$ (@ex:pshf-sieves), và mỗi $g$ giữ cố định cả hai. Vậy $\Omega$ là tập $\{0, 1\}$ với tác động tầm thường. Do đó logic của các $G$-tập là cổ điển. Mục 1.7 chỉ ra rằng các grupoit là những phạm trù duy nhất có tính chất này.

Một vị nhóm có thể có nhiều giá trị chân lý hơn. Cho $M = \{1, e\}$ với $ee = e$. Các iđêan phải của nó là $\varnothing$, $\{e\}$ và $M$, nên $\Omega$ có ba phần tử. Với một tập con $A$ của một $M$-tập, giá trị $\{e\}$ tại $x$ nói rằng $x \notin A$ nhưng $x \cdot e \in A$. Tác động của $e$ lên $\Omega$ là kéo lùi $e^* S = \{ m : em \in S \}$. Nó đưa $\{e\}$ tới $M$ và giữ cố định hai giá trị còn lại. Vậy phép hạn chế theo $e$ biến “sau $e$” thành “bây giờ”.

Các phép thử của `examples/F10/sieves` đếm các sàng của một số vị nhóm. Chẳng hạn, vị nhóm mọi ánh xạ từ một tập có hai phần tử vào chính nó có năm iđêan phải, nên có năm giá trị chân lý.

## Đồ thị

Với các đồ thị, $\Omega(V)$ có hai sàng $\top = \{1_V\}$ và $\bot = \varnothing$, và $\Omega(E)$ có năm sàng của @fig:pshf-sieves-edge. Vậy $\Omega$ là một đồ thị có hai đỉnh và năm cạnh. Nguồn của một cạnh $S$ là $S \cdot s = s^* S = \{ g : sg \in S \}$. Mũi tên duy nhất đi vào $V$ là $1_V$, nên nguồn là $\top$ khi $s \in S$ và là $\bot$ khi $s \notin S$. Đích được tìm theo cùng cách với $t$.

::: example ex:pshf-omega-graph (Các giá trị chân lý của một cạnh)
Cho $A$ là một đồ thị con của $X$ và cho $e$ là một cạnh của $X$. Khi đó $\chi_A(e)$ là một trong năm cạnh của $\Omega$, mà @fig:pshf-omega-graph vẽ, và mỗi cạnh có một ý nghĩa.

1. Mọi mũi tên: $e$ nằm trong $A$. Đây là một khuyên tại $\top$.
2. $\{s, t\}$: cả hai đầu mút của $e$ nằm trong $A$, nhưng $e$ thì không. Đây là một khuyên thứ hai tại $\top$.
3. $\{s\}$: chỉ có nguồn của $e$ nằm trong $A$. Cạnh này đi từ $\top$ tới $\bot$.
4. $\{t\}$: chỉ có đích của $e$ nằm trong $A$. Cạnh này đi từ $\bot$ tới $\top$.
5. $\varnothing$: không phần nào của $e$ nằm trong $A$. Đây là một khuyên tại $\bot$.
:::

::: figure fig:pshf-omega-graph {fig=f10-pshf-omega-graph width=0.75}
Vật các giá trị chân lý $\Omega$ của phạm trù các đồ thị. Đỉnh $\top$ nói “đỉnh nằm trong $A$”, và $\bot$ nói rằng nó không nằm trong $A$. Mỗi cạnh trong năm cạnh mang sàng của nó, và @ex:pshf-omega-graph cho ý nghĩa của nó với một cạnh $e$. Chương trình tính hai đầu mút của mỗi cạnh theo quy tắc $S \cdot s = s^* S$.
:::

Trong @ex:pshf-classify cạnh $a$ có cả hai đầu mút trong $A$, nên nó đi tới khuyên $\{s, t\}$. Cạnh $b$ rời khỏi $A$, nên nó đi tới cạnh $\{s\}$ từ $\top$ tới $\bot$. Ánh xạ $\chi_A$ là một ánh xạ đồ thị vì hai đầu mút của mỗi cạnh đi tới hai đầu mút của giá trị của nó.

Hai khuyên tại $\top$ cho thấy hiện tượng mới chính. Một cạnh có cả hai đầu mút đúng thì không nhất thiết đúng. Trong thế giới của các đồ thị, “cả hai đầu mút nằm trong $A$” và “cạnh nằm trong $A$” là hai giá trị chân lý khác nhau. Chỉ giá trị thứ hai là giá trị $\top$ tại giai đoạn $E$.

Với các đồ thị phản xạ, hình gần như giống hệt. Lại có hai sàng trên $V$ và năm sàng trên $E$, với cùng các đầu mút. Các khuyên được chọn của $\Omega$ là sàng mọi mũi tên tại $\top$ và $\varnothing$ tại $\bot$. Khuyên $\{s, t, sr, tr\}$, đóng vai trò của $\{s, t\}$, là một khuyên của $\Omega$ không được chọn.

::: check chk:pshf-omega-examples
1. Trong xích $[3]$, hãy hạn chế mỗi giá trị chân lý tại giai đoạn $2$ về các giai đoạn $1$ và $0$.
2. Cho $M = \{1, a, b\}$ với $xy = x$ khi $x \ne 1$. Hãy tìm các sàng trên $\ast$.
3. Cho $X$ là đồ thị có một đỉnh và một khuyên, và cho $A$ là đỉnh của nó. Hãy tính $\chi_A$.
:::
