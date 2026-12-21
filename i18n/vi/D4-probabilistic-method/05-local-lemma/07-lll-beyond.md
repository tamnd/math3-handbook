---
title: Vượt ra ngoài bổ đề địa phương
source: content/D4-probabilistic-method/05-local-lemma/07-lll-beyond.md
source_hash: "fdaa03e2"
translator: agent
reviewed_by: ""
---

Mục này nêu ba hướng xuất phát từ chương: hoán vị ngẫu nhiên, tô màu cạnh theo danh sách, và giới hạn của phương pháp.

## Tập ngang Latinh

Cho $M$ là một bảng $n \times n$ các phần tử. Một tập ngang Latinh của $M$ là một tập gồm $n$ ô, mỗi hàng một ô và mỗi cột một ô, với $n$ phần tử đôi một khác nhau. Một tập như vậy là tập các ô $(i, \pi(i))$ với một hoán vị $\pi$ của $[n]$.

::: remark rem:lll-latin (Erdős và Spencer)
Nếu không phần tử nào của $M$ xuất hiện quá $(n - 1)/(4e)$ lần thì $M$ có một tập ngang Latinh [@erdosspencer1991].
:::

Chứng minh lấy $\pi$ đều trong $n!$ hoán vị. Với hai ô $(i, j)$ và $(i', j')$ có $i \ne i'$, $j \ne j'$ và cùng một phần tử, cho $A$ là biến cố $\pi(i) = j$ và $\pi(i') = j'$. Khi đó $\mathbb{P}(A) = 1/(n(n - 1))$, và $\pi$ cho một tập ngang Latinh khi không biến cố nào như vậy xảy ra. Một biến cố loại này không độc lập với các biến cố ở xa nó, vì một hoán vị ràng buộc mọi hàng với nhau. Vậy chứng minh dùng @prop:lll-lopsided. Nối $A$ với mọi biến cố mà hai ô của nó gặp một trong các hàng $i, i'$ hoặc các cột $j, j'$. Erdős và Spencer chứng minh giả thiết của @prop:lll-lopsided cho đồ thị này bằng một lập luận đếm với các phép chuyển vị.

Cho mỗi phần tử xuất hiện không quá $k$ lần. Bốn đường của $A$ chứa không quá $4n$ ô, và mỗi ô trong số đó tạo thành một biến cố với không quá $k - 1$ ô khác. Vậy mỗi biến cố có không quá $d = 4n(k - 1)$ đỉnh kề. Dạng đối xứng của @prop:lll-lopsided, với các trọng số $x = 1/(d + 1)$ như trong chứng minh của @cor:lll-symmetric, đòi hỏi $e \, (d + 1)/(n(n - 1)) \le 1$. Điều này đúng khi $k \le (n - 1)/(4e)$, vì khi đó $d + 1 \le 4nk \le n(n - 1)/e$. Chẳng hạn, nếu mỗi phần tử xuất hiện không quá hai lần thì $n \ge 23$ là đủ, vì $(23 - 1)/(4e) \approx 2.02$.

## Tô màu cạnh theo danh sách

D3 đã định nghĩa chỉ số sắc số danh sách $\operatorname{ch}'(G)$ (@def:lcol-list-chromatic-index) và phát biểu giả thuyết tô màu theo danh sách $\operatorname{ch}'(G) = \chi'(G)$ (@rem:lcol-list-conjecture). Galvin chứng minh nó cho đồ thị hai phần (@thm:lcol-galvin). Năm 1996, J. Kahn chứng minh một dạng tiệm cận: với một đồ thị đơn $G$ có bậc lớn nhất $\Delta$,
$$ \operatorname{ch}'(G) \le (1 + o(1)) \, \Delta \quad \text{khi } \Delta \to \infty . $$
Chứng minh tô các cạnh qua nhiều vòng. Ở mỗi vòng, mọi cạnh chưa tô lấy một màu ngẫu nhiên từ danh sách của nó, và bổ đề địa phương cho thấy có một kết cục giữ mọi danh sách đủ dài và mọi bậc cân bằng. Cuốn sách của Molloy và Reed trình bày đầy đủ phương pháp tô màu nửa ngẫu nhiên này [@molloy2002].

## Giới hạn của phương pháp

Bổ đề địa phương chứng minh rằng có một điểm tốt, và trong khung cảnh các biến, @thm:lll-moser-tardos tìm ra một điểm như vậy. Bản thân bổ đề không cần các biến, như trong ví dụ về hoán vị ở trên. Các cận của chương này có dạng $e \, p \, (d + 1) \le 1$, và @rem:lll-shearer cho thấy hằng số $e$ không thể giảm được với các biến cố tổng quát và $d$ lớn, vì $(d - 1)^{d - 1}/d^d$ gần với $1/(ed)$. Các kết quả tốt hơn cho từng bài toán đến từ nhiều cấu trúc hơn. Với $R(3, k)$, quá trình không chứa tam giác [@bohman2009] và phương pháp nửa ngẫu nhiên của Kim [@kim1995] cho đúng bậc $k^2/\ln k$, tốt hơn @prop:lll-r3k một thừa số $\ln k$.

Bổ đề chỉ cho một cận dưới của $\mathbb{P}\big( \bigcap_i A_i^c \big)$, và cận này thường nhỏ theo hàm mũ. Chương 9 chứng minh bất đẳng thức Janson, cho một cận trên của xác suất này với các biến cố thuộc một dạng đặc biệt. Chương 8 chứng minh bất đẳng thức tương quan của Harris, cho cận dưới $\prod_i \mathbb{P}(A_i^c)$ với các biến cố tăng, không có điều kiện nào về sự phụ thuộc.

::: check chk:lll-beyond
1. Trong chứng minh của @rem:lll-latin, vì sao @thm:lll-general không đủ?
2. Mỗi phần tử của một bảng $100 \times 100$ xuất hiện không quá 9 lần. Theo @rem:lll-latin, bảng này có tập ngang Latinh không?
3. Vì sao @thm:lll-moser-tardos ở dạng đã nêu không áp dụng được cho các hoán vị ngẫu nhiên?
:::
