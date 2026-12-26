---
title: "Điều gì còn mở và điều gì được tuyên bố"
source: content/D7-extremal-combinatorics/11-graph-limits/08-glim-status.md
source_hash: "06e13487"
translator: agent
reviewed_by: ""
---

## Đồ thị cưỡng bức

Với chu trình độ dài 4, ta có nhiều hơn bất đẳng thức @eq:glim-four-cycle. Đẳng thức chỉ xảy ra với các hằng số (@exr:glim-c4-equality), và đó là lý do hai con số quyết định được một dãy đồ thị có tựa ngẫu nhiên hay không.

::: definition def:glim-forcing (Đồ thị cưỡng bức)
Một đồ thị $H$ là một **đồ thị cưỡng bức** nếu mỗi graphon $W$ thỏa mãn $t(H, W) = t(K_2, W)^{e(H)}$ đều bằng một hằng số hầu khắp nơi.
:::

Có một dạng tương đương cho các đồ thị. Cho $G_n$ là các đồ thị có số đỉnh tiến ra vô cùng, với $t(K_2, G_n) \to p$ và $t(H, G_n) \to p^{e(H)}$. Theo tính compact, như trong chứng minh của @prop:glim-quasirandom, và theo @thm:glim-sampling, $H$ là một đồ thị cưỡng bức khi và chỉ khi mỗi dãy như vậy là tựa ngẫu nhiên với mật độ $p$, với mỗi $p \in [0, 1]$.

::: proposition prop:glim-forcing (Các đồ thị cưỡng bức là đặc biệt)
Cho $H$ là một đồ thị cưỡng bức. Khi đó $H$ có tính chất Sidorenko, là đồ thị hai phía, và chứa một chu trình.
:::

::: proof
Nếu $H$ là một rừng, thì $t(H, W) = t(K_2, W)^{e(H)}$ với graphon $W$ của $K_2$, vì mọi bậc của graphon này bằng $\frac{1}{2}$ (xem câu hỏi thứ hai của @sec:glim-sidorenko). Graphon này không phải là hằng số. Do đó $H$ chứa một chu trình, và nói riêng, chứa một đỉnh có bậc ít nhất là 2.

Giả sử $H$ không có tính chất Sidorenko. Khi đó có một graphon $W_0$ thỏa mãn $t(H, W_0) < p^{e(H)}$ với $p = t(K_2, W_0)$, và $0 < p < 1$. Đặt $a = \sqrt{p}$, và cho $W_1$ bằng 1 trên $[0, a]^2$ và bằng 0 ở những nơi khác. Hàm này có mật độ cạnh $p$. Gọi $r$ là số đỉnh không cô lập của $H$. Khi đó $r < 2 e(H)$, và $t(H, W_1) = a^r > a^{2 e(H)} = p^{e(H)}$. Mọi graphon $(1 - s) W_0 + s W_1$ với $0 \le s \le 1$ đều có mật độ cạnh $p$, và mật độ của $H$ là một đa thức theo $s$. Do đó với một $s$ nào đó thỏa mãn $0 < s < 1$, mật độ này bằng $p^{e(H)}$. Vì $H$ là một đồ thị cưỡng bức, ta có $(1 - s) W_0 + s W_1 = p$ hầu khắp nơi. Do đó $W_0 < p$ hầu khắp nơi trên hình vuông $[0, a]^2$, và $W_0 > p$ hầu khắp nơi ở ngoài hình vuông này. Cùng lập luận đó với $[1 - a, 1]^2$ thay cho $[0, a]^2$ cho $W_0 < p$ trên hình vuông mới và $W_0 > p$ ở ngoài hình vuông mới. Hai hình vuông khác nhau một tập có diện tích dương, vì $0 < a < 1$. Đây là một mâu thuẫn. Vậy $H$ có tính chất Sidorenko, và theo @exr:glim-bipartite, đồ thị này là đồ thị hai phía.
:::

*Giả thuyết cưỡng bức* của J. Skokan và L. Thoma nói điều ngược lại: mọi đồ thị hai phía có chứa chu trình đều là đồ thị cưỡng bức. Theo mệnh đề trên, và theo @prop:glim-sidorenko-basic cho các rừng, giả thuyết này sẽ kéo theo giả thuyết Sidorenko.

## Những điều đã biết

Cả hai phát biểu đều là giả thuyết. Ngoài các trường hợp có chứng minh trong chương này, tài liệu có các kết quả sau.

- H. Hatami chứng minh tính chất Sidorenko cho các đồ thị siêu lập phương và cho các đồ thị khác mà mật độ của chúng xác định một chuẩn [@hatami2010]. Trường hợp mới nhỏ nhất là @exr:glim-cube.
- D. Conlon, J. Fox và B. Sudakov chứng minh @thm:glim-cfs và rút ra một dạng xấp xỉ của giả thuyết cho mọi đồ thị hai phía. Với một lớp lớn các đồ thị hai phía, họ cũng chứng minh rằng đó là các đồ thị cưỡng bức [@conlonfoxsudakov2010].
- D. Conlon, J. H. Kim, C. Lee và J. Lee chứng minh tính chất này cho các đồ thị có một số phân tích cây nhất định, cho các đồ thị thu được khi chia nhỏ các cạnh của một số đồ thị, và cho tích của một chu trình chẵn với một đồ thị có tính chất này [@conlonkim2018].
- D. Conlon và J. Lee chứng minh tính chất này cho các đồ thị hai phía mà số đỉnh của mỗi bậc ở một phía thỏa mãn một điều kiện chia hết. Do đó mỗi đồ thị hai phía đều có một cách thổi phồng một phía để được một đồ thị có tính chất này [@conlonlee2021].

Một bản thảo ngày 23 tháng 9 năm 2026 của OpenAI tuyên bố rằng giả thuyết Sidorenko là sai [@openai2026i]. Bản thảo đưa ra một đồ thị hai phía liên thông có 35 đỉnh và 66 cạnh, và tuyên bố rằng mật độ của đồ thị này trong một đồ thị hữu hạn nào đó nhỏ hơn cận @eq:glim-sidorenko. Bản thảo cũng tuyên bố rằng đồ thị này bác bỏ giả thuyết cưỡng bức. Bản thảo chưa được bình duyệt. Các tác giả của bản thảo cũng tuyên bố có một chứng minh hình thức trong Lean cho phát biểu thứ nhất, nhưng không có cho phát biểu thứ hai. Vào tháng 12 năm 2026, chúng tôi không biết một chứng minh hay một sự bác bỏ nào đã được bình duyệt. Vì vậy cuốn sách này coi cả hai phát biểu là giả thuyết, và không lập luận nào ở đây dùng đến tuyên bố đó.

## Các mảng hoán đổi được

Graphon có một nguồn gốc thứ hai trong lý thuyết xác suất. Trong một đồ thị W-ngẫu nhiên vô hạn (@def:glim-random-graph), các phần tử $X_{ij}$ của ma trận kề là các biến ngẫu nhiên có phân phối đồng thời không thay đổi khi ta đổi tên các đỉnh. D. Aldous nghiên cứu các mảng ngẫu nhiên có phân phối không đổi khi hoán vị các hàng và hoán vị các cột. Ông chứng minh rằng mỗi mảng như vậy có cùng phân phối với một mảng $X_{ij} = F(\alpha, \xi_i, \eta_j, \lambda_{ij})$, trong đó $F$ là một hàm, còn $\alpha$, $\xi_i$, $\eta_j$, $\lambda_{ij}$ là các biến độc lập có phân phối đều [@aldous1981]. Với các mảng đối xứng gồm các số 0 và 1, có một dạng tương tự, trong đó các hàng và các cột dùng cùng một hoán vị. P. Diaconis và S. Janson chỉ ra rằng đây cũng chính là lý thuyết giới hạn đồ thị [@diaconisjanson2008]. Lấy một đồ thị ngẫu nhiên vô hạn có phân phối không phụ thuộc vào tên của các đỉnh. Đồ thị này là một hỗn hợp của các đồ thị $\mathbb{G}(\infty, W)$: trước hết $W$ được chọn ngẫu nhiên, rồi sau đó đồ thị được chọn. Kết quả này tổng quát hóa định lý de Finetti về các dãy hoán đổi được. Các kết quả này được phát biểu ở đây mà không chứng minh.

Cách mô tả thứ ba chỉ dùng các mật độ. Với một graphon $W$, ánh xạ $H \mapsto t(H, W)$ là một danh sách các số, và theo @thm:glim-equivalence, danh sách này xác định $W$, sai khác khoảng cách lát cắt 0. Chương 10 làm việc với các danh sách như vậy thay cho graphon.

::: check chk:glim-status
1. Tại sao một đồ thị không chứa chu trình không thể là đồ thị cưỡng bức?
2. Theo @prop:glim-forcing, tam giác không phải là đồ thị cưỡng bức. Hãy kiểm tra trực tiếp điều này: đặt $r_1 = 1$ trên $[0, \frac{1}{2})$ và $-1$ ở những nơi khác, đặt $r_2 = 1$ trên $[0, \frac{1}{4}) \cup [\frac{1}{2}, \frac{3}{4})$ và $-1$ ở những nơi khác, và đặt $W(x, y) = \frac{1}{2} + \frac{1}{4} r_1(x) r_1(y) - \frac{1}{4} r_2(x) r_2(y)$. Chứng minh rằng $t(K_3, W) = \frac{1}{8}$.
3. Trong mảng $X_{ij}$ của một đồ thị W-ngẫu nhiên vô hạn, graphon dùng những biến nào trong công thức của Aldous?
:::
