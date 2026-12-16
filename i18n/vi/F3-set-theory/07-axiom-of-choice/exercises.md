---
title: Bài tập
source: content/F3-set-theory/07-axiom-of-choice/exercises.md
source_hash: "b1a4a338"
translator: agent
reviewed_by: ""
---

::: exercise exr:cho-finite-families {level=1}
Cho $\mathcal{F} = \{\{1, 2\}, \{3\}, \{2, 5, 7\}\}$.

1. Hãy viết ra một hàm chọn cho $\mathcal{F}$, dưới dạng một tập các cặp.
2. $\mathcal{F}$ có bao nhiêu hàm chọn?
3. Một họ $n$ tập rời nhau có số phần tử $k_1, \dots, k_n \ge 1$. Họ đó có bao nhiêu hàm chọn, và bao nhiêu tập đại diện?
:::

::: exercise exr:cho-maximal-small {level=1}
Hãy tìm các phần tử tối đại của mỗi tập sắp thứ tự bộ phận sau, và cho biết nó có phần tử lớn nhất hay không.

1. $\{1, 2, \dots, 10\}$ được sắp theo quan hệ chia hết.
2. Các tập con thực sự của $\{1, 2, 3\}$, được sắp theo quan hệ bao hàm.
3. $\mathbb{Z}$ với thứ tự thông thường.
:::

::: exercise exr:cho-chains-bounds {level=1}
1. Trong $\mathcal{P}(\omega)$ được sắp theo quan hệ bao hàm, hãy tìm các cận trên của xích gồm các tập $\{0, 1, \dots, n\}$ với $n \in \omega$. Cận trên nào nhỏ nhất?
2. Trong khoảng $(0, 1)$ với thứ tự thông thường, xích $(0, \tfrac{1}{2})$ có cận trên không? Xích $(0, 1)$ thì sao?
3. Hãy giải thích vì sao $(0, 1)$ không có phần tử tối đại, và giả thiết nào của bổ đề Zorn không thỏa.
:::

::: exercise exr:cho-forms-proof {level=2}
Hãy chứng minh trực tiếp, trong ZF, rằng phần 2 của @prop:cho-forms kéo theo phần 1, và phần 3 kéo theo phần 2. Với chiều thứ hai, hãy dùng phép chiếu từ tập các cặp $(i, a)$ với $a \in A_i$ lên $I$.
:::

::: exercise exr:cho-independent-graph {level=2}
1. Hãy chứng minh bằng bổ đề Zorn, chứ không bằng bổ đề Tukey, rằng mỗi đồ thị có một tập độc lập tối đại.
2. Cho $G$ là đồ thị trên $\omega$ có một cạnh giữa $n$ và $n + 1$ với mỗi $n$. Hãy chỉ ra rằng các số chẵn tạo thành một tập độc lập tối đại. Hãy tìm một tập độc lập tối đại chứa $1$ và $4$.
:::

::: exercise exr:cho-finite-extension {level=2}
Hãy chứng minh, bằng quy nạp theo số phần tử và không dùng tiên đề chọn, rằng mỗi thứ tự bộ phận trên một tập hữu hạn có một mở rộng tuyến tính. Sau đó hãy chứng minh rằng một thứ tự bộ phận hữu hạn có đúng một mở rộng tuyến tính là một thứ tự toàn phần.
:::

::: exercise exr:cho-count-extensions {level=2 compute=true}
Hãy dùng gói `examples/F3/zorn`, hoặc đếm bằng tay.

1. Hãy đếm các mở rộng tuyến tính của thứ tự không có cặp nào so sánh được trên $n$ điểm, với $n = 1, \dots, 5$. Hãy đưa ra công thức.
2. Hãy đếm các mở rộng tuyến tính của $\{0, 1\} \times \{0, 1\}$ với thứ tự $(a, b) \le (c, d)$ nếu $a \le c$ và $b \le d$.
3. Hãy đếm các mở rộng tuyến tính của các tập con của $\{1, 2, 3\}$ được sắp theo quan hệ bao hàm.
4. Hãy đếm các mở rộng tuyến tính của các ước của $12$, và so sánh với @fig:cho-szpilrajn.
:::

::: exercise exr:cho-szpilrajn-step {level=3}
Cho $M$ là một thứ tự bộ phận trên $A$, và cho $a, b \in A$ không so sánh được trong $M$. Hãy chứng minh rằng $M' = M \cup \{(x, y) : x \mathrel{M} a \text{ và } b \mathrel{M} y\}$ là một thứ tự bộ phận. Điều này hoàn tất chứng minh của @thm:cho-szpilrajn.
:::

::: exercise exr:cho-zorn-from-hausdorff {level=3}
Hãy chứng minh trong ZF rằng nguyên lý cực đại Hausdorff (@prop:cho-hausdorff) kéo theo bổ đề Zorn.
:::

::: exercise exr:cho-comparability-choice {level=3}
Hãy chứng minh trong ZF rằng mệnh đề “mỗi tập có một đơn ánh vào một số thứ tự nào đó” kéo theo tiên đề chọn. Sau đó hãy giải thích @prop:cho-comparability đưa tính so sánh được về mệnh đề này như thế nào, và chứng minh của nó dùng tiên đề thay thế ở đâu.
:::

::: exercise exr:cho-tukey-choice {level=3}
Hãy chứng minh trong ZF rằng bổ đề Tukey kéo theo tiên đề chọn. Hãy chỉ ra rằng các hàm chọn bộ phận của một họ $\mathcal{F}$ các tập khác rỗng, xem như các tập cặp, tạo thành một họ có đặc trưng hữu hạn.
:::

::: exercise exr:cho-dc-cc {level=3}
Hãy chứng minh trong ZF rằng tiên đề chọn phụ thuộc kéo theo tiên đề chọn đếm được. Cho $(A_n)_{n \in \omega}$ là các tập khác rỗng. Hãy áp dụng $\mathsf{DC}$ cho tập các dãy hữu hạn $(a_0, \dots, a_{n-1})$ với $a_i \in A_i$, và quan hệ “$t$ mở rộng $s$ thêm một số hạng”.
:::

::: exercise exr:cho-total-order {level=3}
1. Hãy chứng minh từ @thm:cho-szpilrajn rằng mỗi tập có một thứ tự toàn phần.
2. Hãy chứng minh rằng mỗi tập $A$ có một thứ tự toàn phần $\le$ và một hàm chọn ra phần tử nhỏ nhất của mỗi tập con khác rỗng thì được sắp thứ tự tốt bởi $\le$.
3. Hãy giải thích vì sao phần 1 không cho định lý sắp thứ tự tốt.
:::

::: exercise exr:cho-zermelo-proofs {level=4 source=zermelo1908b}
Hãy đọc chứng minh năm 1904 của Zermelo [@zermelo1904] và chứng minh thứ hai năm 1908 của ông [@zermelo1908b], trong bản dịch của van Heijenoort. Mỗi chứng minh dùng hàm chọn như thế nào, và mỗi chứng minh chỉ ra rằng danh sách phủ toàn bộ tập như thế nào? Hãy so sánh cả hai với chứng minh của @thm:cho-well-ordering, chứng minh này dùng số thứ tự và định lý Hartogs.
:::

::: exercise exr:cho-zorn-paper {level=4 source=zorn1935}
Hãy đọc bài báo năm 1935 của Zorn [@zorn1935]. Hãy phát biểu nguyên lý cực đại của ông bằng ngôn ngữ của chương này. Ông chứng minh những định lý nào của đại số bằng nó, và bước nào của mỗi chứng minh kiểm tra rằng một xích có một cận trên?
:::

::: exercise exr:cho-kuratowski-paper {level=4 source=kuratowski1922}
Hãy đọc phần bài báo năm 1922 của Kuratowski [@kuratowski1922] phát biểu nguyên lý cực đại của ông cho các họ tập. Hãy so sánh nó với bổ đề Zorn và với bổ đề Tukey. Nó đặt giả thiết nào lên họ tập, và bài báo chứng minh nó như thế nào?
:::

::: exercise exr:cho-szpilrajn-paper {level=4 source=szpilrajn1930}
Hãy đọc bài báo năm 1930 của Szpilrajn [@szpilrajn1930]. Ông dùng nguyên lý chọn nào để mở rộng một thứ tự bộ phận, và bước đi của ông từ một thứ tự bộ phận tới một thứ tự lớn hơn so với thứ tự $M'$ của @thm:cho-szpilrajn như thế nào?
:::
