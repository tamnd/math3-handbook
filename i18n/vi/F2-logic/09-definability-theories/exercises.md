---
title: Bài tập
source: content/F2-logic/09-definability-theories/exercises.md
source_hash: "985a853e"
translator: agent
reviewed_by: ""
---

::: exercise exr:dfn-small-definable {level=1}
1. Chứng minh rằng mỗi tập con của $\{0, 1, 2, 3\}$ định nghĩa được trong $(\{0, 1, 2, 3\}, <)$.
2. Cho $C_4$ là đồ thị có các đỉnh $0, 1, 2, 3$ và một cạnh giữa $i$ và $i + 1$ theo modulo $4$. Chứng minh rằng $\emptyset$ và $\{0, 1, 2, 3\}$ là các tập con duy nhất định nghĩa được trong $C_4$. Gợi ý: @thm:dfn-automorphism.
3. Những tập con nào của tập đỉnh của $C_4$ định nghĩa được với đỉnh $0$ làm tham số?
:::

::: exercise exr:dfn-which-complete {level=1}
Lý thuyết nào trong các lý thuyết sau là đầy đủ? Nêu lý do cho mỗi câu trả lời.

1. $\operatorname{Th}(\mathbb{Z}, <)$.
2. Lý thuyết của các thứ tự tuyến tính.
3. $\operatorname{Cn}(\{ \forall x \, \forall y \, (x = y) \})$ trong ngôn ngữ rỗng.
4. $\operatorname{Cn}(\emptyset)$ trong ngôn ngữ rỗng.
5. $\mathrm{ACF}_3$.
6. Lý thuyết của các trường đặc số $0$.
:::

::: exercise exr:dfn-two-rounds {level=1}
Chơi trò chơi Ehrenfeucht-Fraïssé trên $(\mathbb{Z}, <)$ và $(\mathbb{Q}, <)$.

1. Hãy cho một chiến lược giúp Duplicator thắng trò chơi $2$ vòng.
2. Hãy cho một chiến lược giúp Spoiler thắng trò chơi $3$ vòng.
3. Tìm một câu có hạng lượng từ $3$ đúng trong một cấu trúc và sai trong cấu trúc kia, và so sánh nó với các nước đi của Spoiler.
:::

::: exercise exr:dfn-real-order {level=2}
Chứng minh rằng các tập $\{0\}$ và $\{1\}$ và quan hệ $\{ (a, b) : a \leq b \}$ định nghĩa được trong $(\mathbb{R}, +, \cdot)$. Gợi ý: một số thực $\geq 0$ đúng khi nó là một bình phương. Suy ra rằng mỗi tự đẳng cấu của $(\mathbb{R}, +, \cdot)$ giữ thứ tự.
:::

::: exercise exr:dfn-evens-z {level=2}
Chứng minh rằng tập các số chẵn không định nghĩa được không cần tham số trong $(\mathbb{Z}, <)$, và nó định nghĩa được không cần tham số trong $(\mathbb{Z}, +)$. Những tập con nào của $\mathbb{Z}$ định nghĩa được không cần tham số trong $(\mathbb{Z}, <)$?
:::

::: exercise exr:dfn-infinite-sets {level=2}
Cho $\mathcal{L}$ là ngôn ngữ rỗng, để một cấu trúc là một tập không rỗng và các công thức chỉ dùng $=$. Đặt $T = \operatorname{Cn}(\{ \lambda_n : n \geq 1 \})$, trong đó $\lambda_n$ nói rằng có ít nhất $n$ phần tử. Chứng minh rằng $T$ phạm trù ở mỗi cỡ vô hạn, và $T$ đầy đủ. Mô tả $\operatorname{Th}(\mathbb{N})$ trong ngôn ngữ này.
:::

::: exercise exr:dfn-z-plus-z {level=2}
Cho $\mathbb{Z} + \mathbb{Z}$ là thứ tự trên $\{0, 1\} \times \mathbb{Z}$ trong đó $(i, a) < (j, b)$ khi $i < j$, hoặc $i = j$ và $a < b$. Nó là hai bản sao của $(\mathbb{Z}, <)$, bản này nối tiếp bản kia. Chứng minh rằng Duplicator thắng trò chơi $n$ vòng trên $(\mathbb{Z}, <)$ và $\mathbb{Z} + \mathbb{Z}$ với mỗi $n$. Gợi ý: điều chỉnh chiến lược khoảng cách của @prop:dfn-linear-orders-rank, và coi hai điểm thuộc hai bản sao khác nhau là cách xa nhau. Suy ra rằng $(\mathbb{Z}, <) \equiv \mathbb{Z} + \mathbb{Z}$.
:::

::: exercise exr:dfn-finite-structure {level=2}
Cho $\mathcal{L}$ là một ngôn ngữ hữu hạn và $\mathfrak{A}$ là một cấu trúc hữu hạn. Tìm một câu $\sigma$ sao cho một cấu trúc $\mathfrak{B}$ thỏa $\sigma$ khi và chỉ khi $\mathfrak{B} \cong \mathfrak{A}$. Suy ra rằng mỗi mô hình của $\operatorname{Th}(\mathfrak{A})$ đẳng cấu với $\mathfrak{A}$, và hai cấu trúc hữu hạn tương đương sơ cấp thì đẳng cấu với nhau.
:::

::: exercise exr:dfn-z-not-categorical {level=2}
Chứng minh rằng $\operatorname{Th}(\mathbb{Z}, <)$ không phạm trù đếm được. Gợi ý: dùng @exr:dfn-z-plus-z. Vì sao điều này không mâu thuẫn với sự kiện $\operatorname{Th}(\mathbb{Z}, <)$ đầy đủ?
:::

::: exercise exr:dfn-compute {level=2 compute=true}
Với `Winner`, `Rank` và `Table` của examples/F2/efgame, hãy tính $n \leq 4$ lớn nhất sao cho Duplicator thắng trò chơi $n$ vòng trên $L_m$ và $L_k$, với $1 \leq m, k \leq 9$. In bảng ra và tìm một công thức cho ô tại $(m, k)$ khi $m \neq k$. So sánh nó với @prop:dfn-linear-orders-rank và @exr:dfn-linear-orders-sharp. Rồi tính người thắng của trò chơi $2$ vòng trên đường đi có $4$ đỉnh và chu trình $C_4$, xem như các đồ thị.
:::

::: exercise exr:dfn-embed-q {level=3}
Cho $(A, <)$ là một thứ tự tuyến tính đếm được. Chứng minh rằng có một đơn ánh $h \colon A \to \mathbb{Q}$ với $a < a'$ khi và chỉ khi $h(a) < h(a')$. Gợi ý: chỉ dùng các bước tiến của chứng minh @thm:dfn-cantor.
:::

::: exercise exr:dfn-dlo-completions {level=3}
Cho $T_0$ là lý thuyết của các thứ tự tuyến tính trù mật có ít nhất hai phần tử, không có điều kiện nào về các điểm đầu mút.

1. Chứng minh rằng một mô hình đếm được của $T_0$ đẳng cấu với một trong các thứ tự $\mathbb{Q} \cap (0, 1)$, $\mathbb{Q} \cap [0, 1)$, $\mathbb{Q} \cap (0, 1]$ và $\mathbb{Q} \cap [0, 1]$.
2. Suy ra rằng $T_0$ có đúng bốn mở rộng đầy đủ, và hãy cho một câu xác định riêng mỗi mở rộng.
:::

::: exercise exr:dfn-linear-orders-sharp {level=3}
Cho $L_m$ là thứ tự $\{1, \dots, m\}$ như trong @prop:dfn-linear-orders-rank. Chứng minh rằng nếu $m < 2^n - 1$ và $m \neq k$, thì Spoiler thắng trò chơi $n$ vòng trên $L_m$ và $L_k$. Gợi ý: thêm các điểm $0$ và $m + 1$ như trong chứng minh @prop:dfn-linear-orders-rank. Chứng minh bằng quy nạp theo $n$: nếu hai đoạn $[u, v]$ và $[u', v']$ có các đầu mút được ghép với nhau có độ dài $g = v - u$ và $g' = v' - u'$ với $g \neq g'$ và $\min(g, g') < 2^n$, thì Spoiler thắng $n$ vòng chơi bên trong chúng. Ở bước quy nạp, cho Spoiler đi trong đoạn dài hơn.
:::

::: exercise exr:dfn-infinite-sets-qe {level=3}
Cho $T$ là lý thuyết của @exr:dfn-infinite-sets. Chứng minh rằng $T$ có tính chất khử lượng từ. Gợi ý: như trong @lem:dfn-qe-one, chỉ cần khử $\exists y$ khỏi một hội các công thức $y = x_i$ và $\neg y = x_i$. Suy ra rằng các tập con định nghĩa được của một tập vô hạn, có tham số, là các tập hữu hạn và các phần bù của chúng.
:::

::: exercise exr:dfn-ax-frobenius {level=3}
Cho $p$ là một số nguyên tố.

1. Tìm một câu đúng trong $\mathrm{ACF}_2$ và sai trong $\mathbb{C}$. Vậy trong @lem:dfn-lefschetz, không thể thay “vô hạn số nguyên tố” bằng “một số nguyên tố”.
2. Chứng minh rằng $x \mapsto x^p$ là một ánh xạ đơn ánh từ $K_p$ vào chính nó. Gợi ý: $(a - b)^p = a^p - b^p$ trong đặc số $p$. Suy ra từ @lem:dfn-ax-closure rằng mỗi phần tử của $K_p$ có một căn bậc $p$.
3. Cho $\mathbb{F}_p(t)$ là trường các hàm hữu tỉ theo $t$ với hệ số trong $\mathbb{F}_p$. Chứng minh rằng $x \mapsto x^p$ là đơn ánh trên $\mathbb{F}_p(t)$ và $t$ không nằm trong ảnh của nó.
:::

::: exercise exr:dfn-vaught {level=4 source=vaught1954}
Đọc phát biểu của tiêu chuẩn trong [@vaught1954] và so sánh các giả thiết của nó với @thm:dfn-vaught. Dùng tiêu chuẩn đó để chứng minh điều sau. Cho $\mathcal{L} = \{<, P\}$ với $P$ là một ký hiệu quan hệ một ngôi, và cho $T$ nói rằng $<$ là một thứ tự tuyến tính trù mật không có điểm đầu mút. Cho $T$ cũng nói rằng giữa hai phần tử bất kỳ có một phần tử thuộc $P$ và một phần tử không thuộc $P$. Chứng minh rằng $T$ phạm trù đếm được, bằng một lập luận tiến lùi giữ $P$, và $T$ đầy đủ.
:::

::: exercise exr:dfn-ehrenfeucht {level=4 source=ehrenfeucht1961}
[@ehrenfeucht1961] chứng minh tương đương sơ cấp bằng trò chơi. Hãy dùng @thm:dfn-ef để chứng minh hai kết quả theo cách này.

1. Hai thứ tự tuyến tính trù mật bất kỳ không có điểm đầu mút đều tương đương sơ cấp, không dùng @thm:dfn-cantor.
2. Cho $\mathbb{N} + \mathbb{Z}$ là một bản sao của $(\mathbb{N}, <)$ nối tiếp bởi một bản sao của $(\mathbb{Z}, <)$. Chứng minh rằng $(\mathbb{N}, <) \equiv \mathbb{N} + \mathbb{Z}$. Đây là kiểu thứ tự của một mô hình không chuẩn của số học tính tới khối vô hạn đầu tiên của nó, và Chương 10 sẽ quay lại điều này.
:::

::: exercise exr:dfn-langford {level=4 source=langford1926}
[@langford1926] khử lượng từ cho các thứ tự trù mật. Hãy chuyển phương pháp này sang các thứ tự có điểm đầu mút. Cho $T$ là lý thuyết của các thứ tự tuyến tính trù mật có phần tử nhỏ nhất và phần tử lớn nhất, trong ngôn ngữ $\{<, b, e\}$ với các hằng $b$ và $e$ cho hai điểm đầu mút. Chứng minh rằng $T$ có tính chất khử lượng từ, bằng phương pháp của @alg:dfn-dlo-qe với $b$ và $e$ làm các cận bổ sung. Chứng minh rằng thiếu các hằng đó, công thức $\forall y \, (x = y \vee x < y)$ không tương đương trong $T$ với một công thức không có lượng từ.
:::
