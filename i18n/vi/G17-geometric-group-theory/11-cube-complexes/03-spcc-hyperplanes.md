---
title: "Siêu phẳng"
source: content/G17-geometric-group-theory/11-cube-complexes/03-spcc-hyperplanes.md
source_hash: "d601f3e0"
translator: agent
reviewed_by: ""
---

Trong một khối lập phương, mỗi cạnh có các cạnh song song với nó. Ta đi theo chúng từ khối lập phương này sang khối lập phương khác.

Hai cạnh có hướng là *đối nhau* trong một hình vuông nếu chúng là hai cạnh đối và có cùng hướng. Hai cạnh có hướng $e$ và $e'$ của $X$ là *song song* nếu có một dãy $e = e_0, e_1, \dots, e_k = e'$ trong đó $e_{i-1}$ và $e_i$ đối nhau trong một hình vuông của $X$. Một *khối giữa (midcube)* của $[0, 1]^n$ là tập các điểm có $x_i = \frac12$ với một chỉ số $i$. Nó là một khối lập phương $n - 1$ chiều, và nó gặp các cạnh theo hướng $i$ tại trung điểm của chúng.

::: definition def:spcc-hyperplane (Siêu phẳng)
Cho $e$ là một cạnh của $X$. Xét mọi khối giữa của các khối lập phương của $X$ mà gặp một cạnh song song với $e$ hoặc với $\bar e$. Hợp của chúng là **siêu phẳng của một phức lập phương** $X$ *đối ngẫu* với $e$. Hai siêu phẳng $H \neq K$ *cắt nhau* nếu một hình vuông nào đó có một cạnh đối ngẫu với $H$ và cạnh tiếp theo đối ngẫu với $K$. Một siêu phẳng *tự cắt* nếu một hình vuông nào đó có hai cạnh liên tiếp đối ngẫu với nó. Một siêu phẳng *có hai phía* nếu không có cạnh có hướng nào đối ngẫu với nó song song với cạnh ngược của chính cạnh đó.
:::

Hai hướng bất kỳ của một khối lập phương sinh ra một hình vuông, nên các hình vuông thấy được mọi chỗ cắt nhau. Một siêu phẳng cũng được dán từ các khối lập phương. Một đường đi theo các cạnh *cắt* $H$ mỗi lần nó đi qua một cạnh đối ngẫu với $H$.

::: example ex:spcc-klein (Mặt xuyến và chai Klein)
1. Mặt xuyến với từ $a\,b\,a^{-1}b^{-1}$ có hai siêu phẳng đối ngẫu với $a$ và với $b$. Mỗi siêu phẳng là một đường tròn, và chúng cắt nhau.
2. Trong chai Klein với từ $a\,a\,b\,b$, cạnh thứ nhất đối với cạnh thứ ba, và hai hướng dọc theo biên ngược nhau. Vậy $a$ song song với $\bar b$, và cạnh thứ hai cùng cạnh thứ tư cho cùng kết quả này. Có một siêu phẳng. Nó có hai phía, vì $a$ chỉ song song với $\bar b$. Nó tự cắt, vì hai cạnh đầu tiên của hình vuông đều đối ngẫu với nó.
:::

Trong một không gian không có vòng nào, một siêu phẳng không thể quay lại chính nó.

::: theorem thm:spcc-hyperplanes (Sageev)
Cho $X$ là một phức lập phương đơn liên có độ cong không dương.

1. Không siêu phẳng nào tự cắt, mỗi siêu phẳng có hai phía, và $X \setminus H$ có đúng hai thành phần với mỗi siêu phẳng $H$.
2. Xét các đường đi theo các cạnh có cùng hai đầu mút. Một đường đi như vậy có độ dài nhỏ nhất khi và chỉ khi nó cắt mỗi siêu phẳng không quá một lần.
:::

Ta phát biểu định lý này mà không chứng minh. Nó là của Sageev [@sageev1995], và một chứng minh khác nằm trong [@farley2016, Theorem 1.1 and Proposition 5.5]. Vậy số cạnh của một đường đi ngắn nhất từ $x$ đến $y$ là số siêu phẳng tách $x$ khỏi $y$ (@fig:spcc-hyperplanes). Với các cây và các tích của hai cây, có một chứng minh ngắn.

::: figure fig:spcc-hyperplanes {fig=g17-spcc-hyperplanes width=0.95}
Một phức lập phương đơn liên có chiều $2$ và các siêu phẳng của nó (các đường tô màu). Đường đi theo các cạnh vẽ bằng nét đậm từ $x$ đến $y$ có $7$ cạnh và cắt $7$ siêu phẳng khác nhau, nên nó ngắn nhất có thể. Đường đi vẽ bằng nét đứt có $9$ cạnh, và nó cắt một siêu phẳng hai lần.
:::

::: proposition prop:spcc-trees (Các cây và các tích của hai cây)
@thm:spcc-hyperplanes đúng nếu $X$ là một cây, và nếu $X = T_1 \times T_2$ với hai cây.
:::

::: proof
Cho $X$ là một cây. Không có hình vuông nào, nên siêu phẳng đối ngẫu với một cạnh $e$ là trung điểm của cạnh đó. Khi bỏ điểm này, cây tách thành hai thành phần. Một đường đi theo các cạnh không có đoạn quay lui $e\bar e$ là đường đi duy nhất có các đầu mút của nó, sai khác các đoạn quay lui. Nó không đi qua cạnh nào hai lần, và nó ngắn nhất. Một đường đi có một đoạn quay lui thì không ngắn nhất, và nó cắt trung điểm của $e$ hai lần.

Cho $X = T_1 \times T_2$. Các hình vuông là các tích $e \times f$ của một cạnh $e$ của $T_1$ và một cạnh $f$ của $T_2$. Trong hình vuông đó, $e \times \{y\}$ và $e \times \{y'\}$ đối nhau với hai đầu mút $y, y'$ của $f$. Vì $T_2$ liên thông, các cạnh song song với cạnh có hướng $e \times \{y\}$ là các cạnh $e \times \{z\}$ có cùng hướng, với mọi đỉnh $z$ của $T_2$. Gọi $m_e$ là trung điểm của $e$. Vậy các siêu phẳng là các tập $\{m_e\} \times T_2$ và $T_1 \times \{m_f\}$. Mỗi siêu phẳng có hai phía, và không siêu phẳng nào tự cắt. Phần bù của $\{m_e\} \times T_2$ là $(T_1 \setminus m_e) \times T_2$ và có hai thành phần.

Cho $p$ là một đường đi theo các cạnh từ $(x, y)$ đến $(x', y')$. Các cạnh của $p$ theo hướng của $T_1$ tạo thành một đường đi theo các cạnh $p_1$ từ $x$ đến $x'$ trong $T_1$. Các cạnh còn lại tạo thành một đường đi $p_2$ từ $y$ đến $y'$ trong $T_2$. Độ dài của $p$ là tổng các độ dài của $p_1$ và $p_2$, và $p_1$, $p_2$ có thể là hai đường đi bất kỳ với các đầu mút này. Vậy $p$ ngắn nhất khi và chỉ khi $p_1$ và $p_2$ ngắn nhất. Theo phần thứ nhất, điều này đúng khi và chỉ khi $p_1$ đi qua mỗi cạnh $e$ không quá một lần, và $p_2$ đi qua mỗi $f$ cũng vậy. Nhưng số lần $p$ cắt $\{m_e\} \times T_2$ bằng số lần $p_1$ đi qua $e$.
:::

Các siêu phẳng cũng dẫn từ các nhóm đến các phức lập phương. Cho $G$ là một nhóm hữu hạn sinh với một nhóm con $H$ sao cho một lân cận nào đó của $H$ cắt đồ thị Cayley của $G$ thành hai phần lớn. Từ các nhóm con như vậy, Sageev đã dựng một phức lập phương CAT(0) mà $G$ tác động lên, trong đó các ảnh tịnh tiến của các lát cắt trở thành các siêu phẳng [@sageev1995]. Mục 11.7 dùng một phức thuộc loại này.

::: check chk:spcc-hyperplanes
1. Mặt phẳng $\mathbb{R}^2$ với các đỉnh trong $\mathbb{Z}^2$ là một tích của hai cây. Các siêu phẳng của nó là gì, và có bao nhiêu siêu phẳng tách $(0, 0)$ khỏi $(3, -2)$?
2. Một dải Möbius là một hình vuông với từ $a\,b\,a\,c$. Tìm các siêu phẳng của nó. Siêu phẳng nào chỉ có một phía?
:::
