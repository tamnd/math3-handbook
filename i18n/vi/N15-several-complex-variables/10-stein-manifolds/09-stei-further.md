---
title: "Các định lý khác"
source: content/N15-several-complex-variables/10-stein-manifolds/09-stei-further.md
source_hash: "ff63be03"
translator: agent
reviewed_by: ""
---

Ta phát biểu bốn định lý về các đa tạp Stein mà không chứng minh. Định lý thứ nhất nói rằng các đa tạp Stein liên thông là các đa tạp con của một $\mathbb{C}^N$ nào đó. Định lý thứ hai nhận ra chúng bằng một hàm thực. Định lý thứ ba bao gồm mọi mặt Riemann mở, và định lý thứ tư so sánh các bài toán chỉnh hình với các bài toán liên tục.

::: theorem thm:stei-embedding (Phép nhúng) {lean="none: phát biểu không kèm chứng minh, thư viện không có đa tạp Stein"}
Cho $X$ là một đa tạp Stein liên thông có số chiều $n \ge 1$. Khi đó $X$ song chỉnh hình với một đa tạp con đóng của $\mathbb{C}^{2n + 1}$. Với $n \ge 2$, $X$ song chỉnh hình với một đa tạp con đóng của $\mathbb{C}^N$, trong đó $N = \lfloor 3n/2 \rfloor + 1$.
:::

Trong @prop:stei-polyhedra, ta đã nhúng từng phần của $X$ vào các hộp. Bishop và Narasimhan đã tìm ra một ánh xạ cho cả $X$ [@bishop1961; @narasimhan1960]. Eliashberg và Gromov [@eliashberggromov1992] và Schürmann đã chứng minh khẳng định thứ hai. Với mỗi $n \ge 2$, có những ví dụ mà $N$ không thể nhỏ hơn. Với $n = 1$, định lý cho ta $\mathbb{C}^3$. Ta không biết mỗi mặt Riemann mở có phải là một đa tạp con đóng của $\mathbb{C}^2$ hay không. Bài tổng quan [@forstnericlarusson2011, Mục 2] liệt kê các kết quả này.

## Các hàm thực

Một hàm trơn $\varphi : X \to \mathbb{R}$ là đa điều hòa dưới ngặt nếu nó có tính chất này trong mỗi bản đồ, tức là nếu dạng Levi của nó xác định dương tại mỗi điểm. Theo quy tắc dây chuyền, điều này không phụ thuộc vào bản đồ. Hàm này là hàm vét cạn nếu mọi tập $\{\varphi \le c\}$ đều compact.

::: theorem thm:stei-grauert (Grauert) {lean="none: phát biểu không kèm chứng minh, thư viện không có đa tạp Stein"}
Một đa tạp phức là đa tạp Stein khi và chỉ khi nó có một hàm vét cạn trơn đa điều hòa dưới ngặt.
:::

Đối với các tập mở trong $\mathbb{C}^n$, đây là lời giải của bài toán Levi trong @sec:lvpb-theorem, cùng với @thm:plsh-exhaustion. Grauert đã chứng minh định lý cho các đa tạp [@grauert1958]. Với $X$ liên thông, một chiều suy ra từ @thm:stei-embedding: trên một đa tạp con đóng của $\mathbb{C}^N$, hàm $|z|^2$ là một hàm vét cạn như vậy. Trong một bản đồ, $\frac{i}{2}\partial\bar\partial\varphi$ là dạng @eq:stei-kahler với ma trận của dạng Levi. Vậy mỗi đa tạp Stein có một dạng Kähler.

Theo các phương pháp của lý thuyết Morse, hàm $\varphi$ còn cho thấy một đa tạp Stein có số chiều $n$ có kiểu đồng luân của một phức CW có số chiều nhiều nhất là $n$ [@forstnericlarusson2011, Mục 2]. Kết quả này mạnh hơn @cor:stei-topology.

::: theorem thm:stei-surfaces (Behnke và Stein) {lean="none: phát biểu không kèm chứng minh, thư viện không có đa tạp Stein"}
Mỗi đa tạp phức liên thông có số chiều $1$ và không compact là một đa tạp Stein.
:::

Định lý này được chứng minh trước khi có định nghĩa của đa tạp Stein [@behnkestein1949]. Trong số chiều $2$, định lý không còn đúng, chẳng hạn với $\mathbb{C}^2 \setminus \{0\}$.

## Nguyên lý Oka

Theo @thm:stei-picard, các phân thớ đường thẳng trên một đa tạp Stein có cùng một phân loại theo nghĩa chỉnh hình và theo nghĩa liên tục. Một *phân thớ vectơ* có hạng $r$ được dán từ các tích $U_j \times \mathbb{C}^r$ bằng các ma trận khả nghịch $g_{jk}$ trên $U_j \cap U_k$ với $g_{jk}g_{k\ell} = g_{j\ell}$. Đây là một phân thớ chỉnh hình nếu các $g_{jk}$ chỉnh hình, và là một phân thớ liên tục nếu chúng liên tục. Với $r \ge 2$, các ma trận không giao hoán. Vậy $H^1$ không phải là một nhóm, và không có dãy mũ.

::: theorem thm:stei-bundles (Grauert, phân thớ vectơ) {lean="none: phát biểu không kèm chứng minh, thư viện không có đa tạp Stein"}
Cho $X$ là một đa tạp Stein.

1. Mỗi phân thớ vectơ phức liên tục trên $X$ đẳng cấu, như một phân thớ liên tục, với một phân thớ chỉnh hình.
2. Hai phân thớ vectơ chỉnh hình trên $X$ đẳng cấu như các phân thớ liên tục thì đẳng cấu như các phân thớ chỉnh hình.
:::

Định lý này lấy từ [@grauert1958b]. Bổ đề Cartan là trường hợp của định lý này đối với hai hộp. Một phân thớ với một ma trận $M$ trên $K' \cap K''$ là tầm thường, và $M = c'c''$ nói rằng phân thớ này tầm thường theo nghĩa chỉnh hình.

Một đẳng cấu giữa hai phân thớ là một lát cắt của một phân thớ thứ ba, có các thớ là các bản sao của nhóm các ma trận khả nghịch. Vậy phần 2 nói rằng một lát cắt liên tục có thể được thay bằng một lát cắt chỉnh hình. **Nguyên lý Oka** là phát biểu này ở dạng tổng quát: *trên một đa tạp Stein, một bài toán có nghiệm trong các hàm liên tục thì có nghiệm trong các hàm chỉnh hình*. Đây là một quy tắc để tìm ra các định lý, và mỗi trường hợp cần một chứng minh.

Bạn thấy trong @fig:stei-oka dạng hiện đại của nguyên lý, có thêm phép biến dạng. Những thớ nào được phép? Cho $Y$ là một đa tạp phức và cho $K \subseteq \mathbb{C}^m$ là tập compact và lồi. Cho $g$ là một ánh xạ chỉnh hình từ một lân cận của $K$ đến $Y$. Ta gọi $Y$ là một *đa tạp Oka* nếu mỗi $g$ như vậy, với mọi $m$ và $K$, trên $K$ là giới hạn đều của các ánh xạ chỉnh hình $\mathbb{C}^m \to Y$. Khi đó mỗi ánh xạ liên tục từ một đa tạp Stein đến $Y$ có thể được biến dạng thành một ánh xạ chỉnh hình [@forstneric2023, Định lý 1.2]. Cuốn sách [@forstneric2017] có chứng minh. Với $Y = \mathbb{C}$, điều kiện này là định lý Runge cho các tập lồi. Mặt phẳng bỏ đi hai điểm không phải là đa tạp Oka, vì mọi hàm nguyên có giá trị trong đó đều là hằng (định lý Picard nhỏ, @sec:laur-essential).

::: figure fig:stei-oka {fig=n15-stei-oka width=0.85}
Các lát cắt của một phân thớ trên $X$, vẽ trên một đường thẳng. Mỗi đường thẳng đứng là một thớ. Một lát cắt liên tục $\sigma_0$ được biến dạng qua các lát cắt liên tục thành một lát cắt chỉnh hình $\sigma_1$.
:::

Một *mặt K3* là một đa tạp phức compact liên thông có số chiều $2$, đơn liên và có một dạng chỉnh hình kiểu $(2, 0)$ không có không điểm. Một bản thảo ngày 23 tháng 9 năm 2026 khẳng định rằng mỗi mặt K3 là một đa tạp Oka [@openai2026k3].

## Một câu hỏi của Shafarevich

Cho $Y$ là một đa tạp con đóng liên thông của $\mathbb{P}^N$, và cho $X$ là phủ phổ dụng của $Y$. Shafarevich đã hỏi $X$ có luôn lồi chỉnh hình hay không. Một trường hợp riêng là câu hỏi $X$ có phải là một đa tạp Stein hay không, nếu nó không có tập con giải tích compact nào có số chiều dương. Hai bản thảo khẳng định rằng cả hai câu trả lời đều là “không”. Bản thảo thứ nhất, ngày 23 tháng 9 năm 2026, khẳng định có một $Y$ có số chiều $2$ sao cho $X$ không lồi chỉnh hình [@openai2026shafsurface]. Bản thảo thứ hai, ngày 5 tháng 10 năm 2026, khẳng định có một $Y$ có số chiều $4$ sao cho $X$ không có tập con giải tích compact nào có số chiều dương và không phải là đa tạp Stein [@openai2026shaffourfold].

::: check chk:stei-further
1. Tìm một hàm vét cạn đa điều hòa dưới ngặt trên $\{zw = 1\}$ theo tọa độ $z \in \mathbb{C} \setminus \{0\}$.
2. Với những $n$ nào thì $\lfloor 3n/2 \rfloor + 1$ nhỏ hơn $2n + 1$?
3. Định lý nào của @sec:stei-consequences là trường hợp $r = 1$ của @thm:stei-bundles? Ở đó nhóm nào phân loại các phân thớ?
:::
