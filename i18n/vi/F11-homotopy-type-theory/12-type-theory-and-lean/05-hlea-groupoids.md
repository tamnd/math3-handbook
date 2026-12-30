---
title: "Các không gian bên trong Lean"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/05-hlea-groupoids.md
source_hash: "9bacc94c"
translator: agent
reviewed_by: ""
---

Đẳng thức của Lean không mang dữ liệu, nên một không gian không thể là một kiểu trần của Lean. Nó có thể là một tập hợp với thêm cấu trúc: một tập các điểm, một tập các đường, một tập các đường giữa các đường, và cứ thế. Một grupoit là bước đầu tiên (@sec:pths-groupoid-models). Nó có các vật, các mũi tên và các nghịch đảo, và không có gì ở trên các mũi tên. Mục này bước tiếp tới mọi chiều bằng các tập đơn hình, và chứng minh rằng các grupoit nằm vừa trong đó. Tất cả đều là toán học của các tập hợp, nên Lean có thể phát biểu và chứng minh nó.

## Các đơn hình và các sừng

Viết $[n]$ cho tập $\{0, 1, \ldots, n\}$ với thứ tự của nó.

::: definition def:hlea-simplicial-set (Tập đơn hình, sừng và phức Kan) {lean="none: Mathlib has these notions as SSet, SSet.horn and SSet.KanComplex; no tie in math3-lean yet"}
1. Một tập đơn hình $X$ cho một tập $X_n$ với mỗi $n \ge 0$, và một ánh xạ $\theta^* : X_n \to X_m$ với mỗi ánh xạ $\theta : [m] \to [n]$ bảo toàn thứ tự $\le$. Chúng thỏa mãn $\mathrm{id}^* = \mathrm{id}$ và $(\theta \circ \varphi)^* = \varphi^* \circ \theta^*$. Một phần tử của $X_n$ được gọi là một $n$-đơn hình.
2. Mặt $d_i : X_n \to X_{n-1}$ là $\theta^*$ với ánh xạ đơn ánh $\theta : [n-1] \to [n]$ bỏ qua $i$. Suy biến $s_i : X_{n-1} \to X_n$ là $\theta^*$ với ánh xạ toàn ánh $\theta : [n] \to [n-1]$ nhận giá trị $i$ hai lần. Một đơn hình có dạng $s_i(y)$ được gọi là suy biến.
3. Cho $n \ge 1$ và $0 \le k \le n$. Một sừng $\Lambda^n_k$ trong $X$ là một họ các đơn hình $x_i \in X_{n-1}$, một đơn hình với mỗi $i \in [n]$ mà $i \ne k$, sao cho $d_i(x_j) = d_{j-1}(x_i)$ với mọi $i < j$ mà $i, j \ne k$. Một phần lấp đầy của sừng là một đơn hình $x \in X_n$ với $d_i(x) = x_i$ với mọi $i \ne k$.
4. Một phức Kan là một tập đơn hình trong đó mọi sừng đều có một phần lấp đầy.
:::

Một $n$-đơn hình có các đỉnh $0, \ldots, n$, và $d_i$ bỏ đi đỉnh $i$. Một sừng có mọi mặt của một đơn hình trừ một mặt, mặt đối diện với đỉnh $k$. Các phương trình nói rằng hai mặt trùng nhau ở chỗ chúng gặp nhau, trên các đỉnh khác $i$ và $j$. Với $n = 1$, một sừng là một điểm, và không có phương trình nào.

Hãy đọc các sừng có số chiều 2 như trong Chương 2. Sừng $\Lambda^2_1$ là một đường $p$ từ $0$ tới $1$ và một đường $q$ từ $1$ tới $2$. Một phần lấp đầy cho một cạnh thứ ba từ $0$ tới $2$, cùng với một tam giác cho thấy cạnh đó là một hợp thành của $p$ và $q$. Các sừng $\Lambda^2_0$ và $\Lambda^2_2$ đòi các hợp thành có dùng một nghịch đảo. @fig:hlea-horn vẽ ba sừng này.

::: figure fig:hlea-horn {fig=f11-hlea-horn width=0.95}
Các sừng $\Lambda^2_1$, $\Lambda^2_0$ và $\Lambda^2_2$ trong thần kinh của một grupoit. Các mũi tên liền nét là đã cho, và mũi tên nét đứt cùng công thức của nó là mũi tên duy nhất hoàn thành tam giác. Các sừng ngoài $\Lambda^2_0$ và $\Lambda^2_2$ cần nghịch đảo của một mũi tên.
:::

## Thần kinh

::: definition def:hlea-nerve (Thần kinh của một phạm trù) {lean="none: Mathlib has it as CategoryTheory.nerve; no tie in math3-lean yet"}
Cho $\mathcal{C}$ là một phạm trù mà các vật của nó tạo thành một tập hợp. Một $n$-đơn hình của thần kinh $N(\mathcal{C})$ gồm các vật $X_0, \ldots, X_n$ và các mũi tên $f_{ij} : X_i \to X_j$ với $0 \le i \le j \le n$, với $f_{ii} = \mathrm{id}$ và $f_{jk} \circ f_{ij} = f_{ik}$ với $i \le j \le k$. Với $\theta : [m] \to [n]$, đơn hình $\theta^*(X, f)$ có các vật $X_{\theta(i)}$ và các mũi tên $f_{\theta(i)\theta(j)}$.
:::

Hợp thành $f_{jk} \circ f_{ij}$ có nghĩa là “trước hết $f_{ij}$, rồi $f_{jk}$”, như với các grupoit tác động của @def:pths-action-groupoid. Trong Mathlib cùng hợp thành này được viết là `f i j ≫ f j k`, với mũi tên thứ nhất ở bên trái, giống như $p \bullet q$ trong cuốn sách này. Hai quy tắc cho $\theta^*$ đúng, vì ta chỉ đổi tên các chỉ số.

::: lemma lem:hlea-nerve-edges (Một đơn hình của thần kinh và các cạnh của nó) {lean="none: a lemma on nerves of this chapter; no tie in math3-lean yet"}
Cho $\mathcal{C}$ là một phạm trù như trên.

1. Các vật $X_0, \ldots, X_n$ và các mũi tên $f_{ij} : X_i \to X_j$ với $i < j$ đến từ một $n$-đơn hình duy nhất khi và chỉ khi $f_{jk} \circ f_{ij} = f_{ik}$ với mọi $i < j < k$.
2. Với mỗi chuỗi mũi tên $X_0 \to X_1 \to \cdots \to X_n$, có đúng một $n$-đơn hình mà các mũi tên $f_{i,i+1}$ của nó là các mũi tên của chuỗi.
3. Với $n \ge 1$, một $n$-đơn hình là suy biến khi và chỉ khi có một $f_{i,i+1}$ là một mũi tên đồng nhất.
:::

::: proof
Phần 1. Các mũi tên $f_{ii}$ phải là các mũi tên đồng nhất, nên đơn hình là duy nhất. Khi đó các phương trình với $i = j$ hoặc $j = k$ là các luật đơn vị. Còn lại là các phương trình với $i < j < k$.

Phần 2. Các phương trình buộc $f_{ij} = f_{j-1,j} \circ \cdots \circ f_{i,i+1}$, nên có nhiều nhất một đơn hình. Với công thức này, $f_{jk} \circ f_{ij} = f_{ik}$ đúng nhờ tính kết hợp, và phần 1 cho đơn hình.

Phần 3. Suy biến $s_i$ lặp lại đỉnh $i$, nên mũi tên của $s_i(y)$ từ $i$ tới $i + 1$ là một mũi tên đồng nhất. Ngược lại, cho $f_{i,i+1}$ là một mũi tên đồng nhất trong $x$. Đơn hình $s_i(d_i(x))$ bỏ đi đỉnh $i$ của $x$ rồi lặp lại đỉnh $i + 1$. Các vật của nó là các vật của $x$, vì $X_i = X_{i+1}$. Mũi tên của nó từ $i$ tới $i + 1$ là một mũi tên đồng nhất, như trong $x$. Với $i \ge 1$, mũi tên của nó từ $i - 1$ tới $i$ là $f_{i-1,i+1} = f_{i,i+1} \circ f_{i-1,i} = f_{i-1,i}$. Các mũi tên khác của chuỗi không thay đổi. Theo phần 2, $s_i(d_i(x)) = x$.
:::

::: example ex:hlea-nerve-two (Thần kinh của nhóm có hai phần tử)
Một nhóm $G$ là một phạm trù có một vật, với các phần tử của $G$ làm mũi tên và $h \circ g := hg$. Theo phần 2 của bổ đề, một $n$-đơn hình của $N(G)$ là một bộ $(g_1, \ldots, g_n)$ các phần tử, nên có $|G|^n$ đơn hình như vậy. Theo phần 3, đơn hình không suy biến khi không có $g_i$ nào là phần tử đơn vị, nên có $(|G| - 1)^n$ đơn hình như vậy.

Với $G := \mathbb{Z}/2$, các số trong các chiều từ $0$ tới $3$ là $1, 2, 4, 8$, và trong mỗi chiều có một đơn hình không suy biến. Đó là bộ $(1, \ldots, 1)$, với $f_{ij} = j - i$ modulo $2$. @fig:hlea-nerve vẽ bốn đơn hình này. Với $S_3$, các số là $1, 6, 36, 216$, và $1, 5, 25, 125$ trong số các đơn hình đó là không suy biến. Chương trình trong examples/F11/nerve đếm cùng các số này từ định nghĩa.
:::

::: figure fig:hlea-nerve {fig=f11-hlea-nerve width=0.95}
Đơn hình không suy biến của $N(\mathbb{Z}/2)$, trong các chiều từ $0$ tới $3$. Cạnh từ $i$ tới $j$ mang phần tử $f_{ij} = j - i$ modulo $2$: các cạnh liền nét mang $1$ và các cạnh nét đứt mang $0$. Dưới mỗi đơn hình là số tất cả các đơn hình có số chiều đó.
:::

## Thần kinh của một grupoit lấp đầy mọi sừng

::: theorem thm:hlea-nerve-kan (Thần kinh của một grupoit là một phức Kan) {lean="none: Mathlib has the inner horns as CategoryTheory.Nerve.quasicategory; our search of December 2026 found no statement for groupoids"}
Cho $\mathcal{G}$ là một grupoit mà các vật của nó tạo thành một tập hợp. Với mọi $n \ge 1$ và $0 \le k \le n$, mọi sừng $\Lambda^n_k$ trong $N(\mathcal{G})$ đều có một phần lấp đầy. Với $n \ge 2$, nó có đúng một phần lấp đầy. Đặc biệt, $N(\mathcal{G})$ là một phức Kan.
:::

Kế hoạch là đọc các mũi tên của phần lấp đầy từ sừng. Với $n \ge 3$, sừng đã có tất cả các mũi tên đó, và câu hỏi là nó cho thấy những phương trình nào. Chỉ các chiều 2 và 3 cần một lập luận.

::: proof
Cho $n = 1$. Một sừng là một vật $X$, và mũi tên đồng nhất của $X$ là một phần lấp đầy.

Cho $n \ge 2$, và cho $(x_i)_{i \ne k}$ là một sừng. Ta gọi tên các đỉnh của $x_i$ theo vị trí của chúng trong $[n]$, nên $x_i$ là một đơn hình trên các đỉnh $[n] \setminus \{i\}$. Gọi một tập $S \subseteq [n]$ là nhìn thấy được nếu nó bỏ qua một $i \ne k$ nào đó. Khi đó $S$ nằm trong mặt $x_i$. Nếu $S$ cũng bỏ qua $j \ne k$, thì các mặt $x_i$ và $x_j$ trùng nhau trên $S$, vì điều kiện của sừng nói rằng chúng trùng nhau trên $[n] \setminus \{i, j\}$. Vậy mỗi đỉnh nhìn thấy được có một vật, mỗi cặp nhìn thấy được $i < j$ có một mũi tên $f_{ij}$, và với mỗi bộ ba nhìn thấy được $i < j < l$, phương trình $f_{jl} \circ f_{ij} = f_{il}$ đúng. Các tập không nhìn thấy được là $[n]$ và $[n] \setminus \{k\}$. Đặc biệt, mọi đỉnh đều nhìn thấy được.

*Chiều 2.* Hai mũi tên đã cho, và mũi tên trên $[2] \setminus \{k\}$ bị thiếu. Phương trình duy nhất là $f_{12} \circ f_{01} = f_{02}$. Ta giải nó để tìm mũi tên bị thiếu:
$$ \begin{aligned} k = 0: \quad f_{12} &= f_{02} \circ f_{01}^{-1}, \\ k = 1: \quad f_{02} &= f_{12} \circ f_{01}, \\ k = 2: \quad f_{01} &= f_{12}^{-1} \circ f_{02}. \end{aligned} $$
Có đúng một nghiệm, và theo phần 1 của @lem:hlea-nerve-edges, nghiệm đó cho đúng một phần lấp đầy.

*Chiều 3.* Một cặp có ít phần tử hơn $[3] \setminus \{k\}$, nên mọi mũi tên đều nhìn thấy được. Có một bộ ba không nhìn thấy được, đó là $[3] \setminus \{k\}$. Ta suy ra phương trình của nó từ ba phương trình kia.

- $k = 0$. Ta cần $f_{23} \circ f_{12} = f_{13}$. Các phương trình nhìn thấy được cho $f_{13} \circ f_{01} = f_{03} = f_{23} \circ f_{02} = f_{23} \circ f_{12} \circ f_{01}$. Hợp thành với $f_{01}^{-1}$ ở bên phải.
- $k = 1$. Ta cần $f_{23} \circ f_{02} = f_{03}$, và $f_{23} \circ f_{02} = f_{23} \circ f_{12} \circ f_{01} = f_{13} \circ f_{01} = f_{03}$.
- $k = 2$. Ta cần $f_{13} \circ f_{01} = f_{03}$, và $f_{13} \circ f_{01} = f_{23} \circ f_{12} \circ f_{01} = f_{23} \circ f_{02} = f_{03}$.
- $k = 3$. Ta cần $f_{12} \circ f_{01} = f_{02}$. Các phương trình nhìn thấy được cho $f_{23} \circ f_{12} \circ f_{01} = f_{13} \circ f_{01} = f_{03} = f_{23} \circ f_{02}$. Hợp thành với $f_{23}^{-1}$ ở bên trái.

*Chiều ít nhất 4.* Tập $[n] \setminus \{k\}$ có ít nhất bốn phần tử, nên mọi cặp và mọi bộ ba đều nhìn thấy được.

Vậy với $n \ge 3$, mọi mũi tên đều đã cho, và mọi phương trình đều đúng. Phần 1 của @lem:hlea-nerve-edges cho đúng một đơn hình $x$ với các mũi tên này. Với $i \ne k$, các đơn hình $d_i(x)$ và $x_i$ có cùng các mũi tên, nên chúng bằng nhau theo cùng phần đó. Do đó $x$ là một phần lấp đầy. Các mũi tên của một phần lấp đầy bất kỳ là các mũi tên đã cho, nên $x$ là phần lấp đầy duy nhất.
:::

Các nghịch đảo chỉ xuất hiện với $k = 0$ và $k = n$, và chỉ trong các chiều 2 và 3. Vậy chứng minh cho thấy nhiều hơn: trong thần kinh của một phạm trù bất kỳ, mỗi sừng trong, với $0 < k < n$, có đúng một phần lấp đầy. Mathlib chứng minh phần tồn tại và gọi một tập đơn hình như vậy là một tựa phạm trù. Các sừng ngoài mang các nghịch đảo trở lại: @exr:hlea-outer-horn cho thấy một phạm trù mà thần kinh của nó lấp đầy mọi sừng $\Lambda^2_0$ là một grupoit. Với $n = 1$, phần lấp đầy không duy nhất. Trong $N(S_3)$, sừng $\Lambda^1_0$ có sáu phần lấp đầy.

## Các kiểu như các phức Kan

Trong một phức Kan tổng quát, một sừng có thể có nhiều phần lấp đầy, và đây là nơi các đường bậc cao xuất hiện. Mô hình của Voevodsky, do Kapulkin và Lumsdaine viết ra chi tiết, đọc các kiểu của cuốn sách này theo cách đó [@kapulkin2021]. Ta phát biểu nó bằng lời, và cuốn sách này không chứng minh nó. Một kiểu đóng là một phức Kan trong ZFC với các bản số không đạt tới được cho các vũ trụ, và các phần tử của nó là các $0$-đơn hình. Một họ các kiểu là một ánh xạ lấp đầy các sừng tương đối với cơ sở của nó. Kiểu đồng nhất $x = y$ là phức của các đường từ $x$ tới $y$. Có một vũ trụ các phức Kan nhỏ, và nó là đơn trị.

Các grupoit của mục này nằm trong bức tranh đó như các kiểu không có đường nào ở trên các mũi tên. Các kiểu là tập hợp là các phức Kan tương đương với một phức rời rạc, không có đường nào ngoài các đường đồng nhất. Các kiểu của Lean dừng lại ở đó. Vậy Lean không thể dùng các kiểu của chính nó làm các kiểu của cuốn sách này. Nó có thể định nghĩa các phức Kan, như Mathlib làm, rồi chứng minh các định lý về mô hình. Đây là một chứng minh hình thức về lý thuyết kiểu đồng luân, chứ không phải một chứng minh trong lý thuyết đó.

::: check chk:hlea-groupoids

1. Một sừng $\Lambda^1_1$ trong $N(\mathcal{G})$ là gì, và các phần lấp đầy của nó là gì?
2. $N(\mathbb{Z}/3)$ có bao nhiêu $4$-đơn hình, và bao nhiêu trong số đó là không suy biến?
3. Bước nào của chứng minh @thm:hlea-nerve-kan thất bại với phạm trù có hai vật và một mũi tên giữa chúng không phải là mũi tên đồng nhất?
:::
