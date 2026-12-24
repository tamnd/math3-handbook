---
title: Hạng tensor và phép nhân ma trận nhanh
source: content/A2-advanced-linear-algebra/11-tensor-products/07-tp-rank.md
source_hash: "835fd1b8"
translator: agent
reviewed_by: ""
---

Cách nhân ở trường phổ thông nhân hai ma trận $n \times n$ bằng $n^3$ phép nhân và $n^3 - n^2$ phép cộng. Năm 1969 Strassen tìm ra một cách nhân hai ma trận $2 \times 2$ bằng bảy phép nhân thay cho tám, và dùng nó để nhân các ma trận $n \times n$ với khoảng $n^{2.81}$ phép tính [@strassen1969]. Mục này cho thấy phát hiện của ông là một khẳng định về hạng của một tensor có ba thừa số, và mọi cận cho một hạng như vậy cho một cận cho chi phí của phép nhân ma trận.

## Ánh xạ song tuyến tính như tensor

Cho $U$, $V$ và $W$ hữu hạn chiều. Theo @thm:tp-universal, một ánh xạ song tuyến tính $\beta : U \times V \to W$ là một ánh xạ tuyến tính $L : U \otimes V \to W$ với $\beta(a, b) = L(a \otimes b)$. Theo @thm:tp-hom và các quy tắc của @thm:tp-isomorphisms, các ánh xạ tuyến tính $U \otimes V \to W$ là các phần tử của
$$ (U \otimes V)^{*} \otimes W \cong U^{*} \otimes V^{*} \otimes W, $$ {#eq:tp-bilinear-tensor}
và một tensor thuần $u \otimes v \otimes w$ với $u \in U^{*}$, $v \in V^{*}$, $w \in W$ là ánh xạ song tuyến tính $(a, b) \mapsto u(a)\,v(b)\,w$. Vậy viết tensor của $\beta$ thành tổng của $r$ tensor thuần cũng chính là viết
$$ \beta(a, b) = \sum_{k=1}^{r} u_k(a)\, v_k(b)\, w_k \qquad \text{với mọi } a \in U,\ b \in V. $$ {#eq:tp-bilinear-algorithm}
Đọc như một chương trình, @eq:tp-bilinear-algorithm tính $r$ dạng tuyến tính của $a$ và $r$ dạng tuyến tính của $b$, nhân chúng theo từng cặp, và trả về các tổ hợp của $r$ tích đó. Các dạng và các tổ hợp chỉ cần phép cộng và phép nhân với hằng số, nên hạng của tensor của $\beta$ là số nhỏ nhất các tích như vậy mà một chương trình có dạng này cần đến.

Ánh xạ quan trọng nhất là tích của các ma trận. Với các ma trận $m \times n$ $A$ và các ma trận $n \times p$ $B$, gọi $E_{ij}$ là các ma trận đơn vị cơ sở và $E^{*}_{ij}$ là cơ sở đối ngẫu, sao cho $E^{*}_{ij}(A) = a_{ij}$. Vì $(AB)_{il} = \sum_j a_{ij} b_{jl}$, tensor của $(A, B) \mapsto AB$ là
$$ \langle m, n, p \rangle = \sum_{i=1}^{m} \sum_{j=1}^{n} \sum_{l=1}^{p} E^{*}_{ij} \otimes E^{*}_{jl} \otimes E_{il}, $$ {#eq:tp-matmul-tensor}
một tổng của $mnp$ tensor thuần. Đây là cách nhân phổ thông, và nó cho thấy hạng của $\langle m, n, p \rangle$ không quá $mnp$. Với các ma trận $2 \times 2$, số đó là 8.

## Bảy tích của Strassen

::: proposition prop:tp-strassen (Đẳng thức Strassen)
Cho $A$ và $B$ là các ma trận $2 \times 2$ với các phần tử $A_{ij}$, $B_{ij}$ trong một vành, không nhất thiết giao hoán. Lập bảy tích
$$ \begin{aligned} M_1 &= (A_{11} + A_{22})(B_{11} + B_{22}), & M_2 &= (A_{21} + A_{22}) B_{11}, & M_3 &= A_{11}(B_{12} - B_{22}), \\ M_4 &= A_{22}(B_{21} - B_{11}), & M_5 &= (A_{11} + A_{12}) B_{22}, & M_6 &= (A_{21} - A_{11})(B_{11} + B_{12}), \\ M_7 &= (A_{12} - A_{22})(B_{21} + B_{22}). \end{aligned} $$ {#eq:tp-strassen-products}
Khi đó các phần tử của $C = AB$ là
$$ C_{11} = M_1 + M_4 - M_5 + M_7, \quad C_{12} = M_3 + M_5, \quad C_{21} = M_2 + M_4, \quad C_{22} = M_1 - M_2 + M_3 + M_6. $$ {#eq:tp-strassen-sums}
Vậy hạng của $\langle 2, 2, 2 \rangle$ không quá 7.
:::

::: proof
Khai triển từng tích và giữ phần tử của $A$ ở bên trái trong mỗi số hạng. Với $C_{12}$, $M_3 + M_5 = A_{11}B_{12} - A_{11}B_{22} + A_{11}B_{22} + A_{12}B_{22} = A_{11}B_{12} + A_{12}B_{22}$, và @exr:tp-strassen-expand làm ba phần tử còn lại theo cùng cách. Không bước nào đổi thứ tự của hai thừa số, nên chứng minh đúng trong mọi vành. Mỗi $M_k$ là $u_k(A)\,v_k(B)$ với các dạng tuyến tính $u_k$ và $v_k$, và @eq:tp-strassen-sums viết $AB = \sum_{k=1}^{7} u_k(A)\, v_k(B)\, W_k$ với các ma trận cố định $W_k$ có các phần tử $0$ và $\pm 1$. Đây là @eq:tp-bilinear-algorithm với $r = 7$.
:::

::: lean prop:tp-strassen
:::

@fig:tp-strassen-products vẽ bảy tensor thuần $u_k \otimes v_k \otimes W_k$. Chương trình vẽ hình kiểm tra rằng tổng của chúng là @eq:tp-matmul-tensor với $m = n = p = 2$, đó là một chứng minh thứ hai của @prop:tp-strassen.

::: figure fig:tp-strassen-products {fig=a2-tp-strassen-products width=1}
Bảy tích của Strassen. Hàng $k$ cho thấy ba lưới $2 \times 2$ ứng với các khối của $A$, của $B$ và của $C$. Trong hai lưới đầu, một ô được đánh dấu $+$ hoặc $-$ đi vào thừa số của $M_k$ với dấu đó. Trong lưới thứ ba, một ô được đánh dấu là một phần tử của $C$ nhận $+M_k$ hoặc $-M_k$. Mỗi hàng là một tensor thuần $u_k \otimes v_k \otimes W_k$, và bảy hàng cộng lại thành tensor $\langle 2, 2, 2 \rangle$ của phép nhân.
:::

Vành trong @prop:tp-strassen có thể là một vành ma trận. Vậy nếu $n$ chẵn, bạn có thể cắt $A$ và $B$ thành bốn khối cỡ $n/2$, tính bảy tích của các khối bằng cùng phương pháp, rồi ghép $C$ lại bằng @eq:tp-strassen-sums. Quy tắc nhân khối của A1 (@prop:block-product) nói rằng kết quả là $AB$.

::: algorithm alg:tp-strassen (Phép nhân Strassen)
1. cho $A$ và $B$ có cỡ $n \times n$, và cho $c$ là một cỡ ngưỡng
2. nếu $n \le c$, trả về $AB$ tính bằng cách nhân phổ thông
3. nếu $n$ lẻ, thêm một hàng không và một cột không vào $A$ và vào $B$, áp dụng thuật toán này, rồi xóa hàng và cột cuối của kết quả
4. cắt $A$ và $B$ thành bốn khối cỡ $n/2$
5. tính $M_1, \dots, M_7$ của @eq:tp-strassen-products, mỗi tích bằng thuật toán này
6. lập bốn khối của $C$ theo @eq:tp-strassen-sums, và trả về $C$
:::

Hàm Go `Strassen` trong `examples/A2/strassen/strassen.go` làm theo các bước này.

Hãy đếm số phép tính với $n = 2^k$ và ngưỡng $c = 1$. Gọi $T(n)$ là số phép cộng, phép trừ và phép nhân các số. Bước 5 làm 10 phép cộng khối và bước 6 làm 8, mỗi phép trên $(n/2)^2$ phần tử, nên
$$ T(1) = 1, \qquad T(n) = 7\,T(n/2) + 18 \left(\frac{n}{2}\right)^{2}. $$
Nghiệm là $T(n) = 7 n^{\log_2 7} - 6 n^2$. Vì $\log_2 7 \approx 2.807$, đây là $O(n^{2.81})$, so với $2n^3 - n^2$ của cách nhân phổ thông. Do các phép cộng thêm vào, số phép tính của Strassen chỉ nhỏ hơn từ $n = 1024$ trở đi, nên một kế hoạch tốt hơn là dừng ở một ngưỡng. Một bước của phương pháp Strassen với cách nhân phổ thông ở dưới cần $7\bigl(2(n/2)^3 - (n/2)^2\bigr) + 18(n/2)^2 = \tfrac74 n^3 + \tfrac{11}{4} n^2$ phép tính, ít hơn $2n^3 - n^2$ ngay khi $n > 15$.

Số phép tính không phải là thời gian. @fig:tp-strassen-speed cho thấy thời gian của hai hàm Go trên một lõi, với ngưỡng 64. Phép nhân Strassen nhanh hơn từ $n = 1536$, và tại $n = 2048$ nó nhanh hơn 1.51 lần, trong khi số phép nhân dự đoán $(8/7)^5 \approx 1.95$. Mỗi phép cộng khối trong `Strassen` cấp phát một ma trận mới, còn các thư viện dùng phương pháp này thực hiện các phép cộng tại chỗ.

::: figure fig:tp-strassen-speed {fig=a2-tp-strassen-speed width=1}
Thời gian của phép nhân phổ thông `Plain` và của `Strassen` với ngưỡng 64, từ các kiểm thử của `examples/A2/strassen`, trên một lõi của một máy chủ AMD EPYC với Go 1.26. (a) Hai thời gian tính bằng giây theo $n$, cả hai trên thang lôgarit. (b) Thời gian của `Plain` chia cho thời gian của `Strassen`: phép nhân Strassen nhanh hơn ở phía trên đường 1, và nó cắt đường này giữa $n = 1024$ và $n = 1536$.
:::

## Số mũ của phép nhân ma trận

::: definition def:tp-omega (Số mũ của phép nhân ma trận) {lean="none: định nghĩa đếm các phép tính số học của một thuật toán, và Mathlib không có mô hình của thuật toán đại số và chi phí của chúng"}
**Số mũ của phép nhân ma trận** trên một trường $F$ là cận dưới đúng $\omega$ của mọi $\tau$ sao cho hai ma trận $n \times n$ trên $F$ có thể nhân với nhau bằng $O(n^{\tau})$ phép cộng, phép trừ và phép nhân trong $F$.
:::

Tích có $n^2$ phần tử và mỗi phần tử cần ít nhất một phép tính, nên $2 \le \omega \le 3$. Thuật toán Strassen cho $\omega \le \log_2 7$. Cùng chứng minh đó đúng cho mọi thuật toán song tuyến tính.

::: theorem thm:tp-rank-omega (Hạng chặn số mũ) {lean="none: phát biểu dùng số mũ của phép nhân ma trận, vốn cần một mô hình của thuật toán và chi phí của chúng mà Mathlib không có"}
Nếu tensor $\langle m, m, m \rangle$ có hạng không quá $r$ thì $\omega \le \log_m r$.
:::

::: proof
Viết $AB = \sum_{k=1}^{r} u_k(A)\, v_k(B)\, W_k$ với các ma trận $m \times m$, như trong @eq:tp-bilinear-algorithm, và gọi $s$ là số phép cộng và phép nhân với hằng số mà nó dùng ngoài $r$ tích. Với $B = I$, các ma trận $W_k$ sinh ra mọi ma trận $m \times m$, nên $r \ge m^2$. Mỗi tích giữ thừa số từ $A$ ở bên trái, nên công thức vẫn đúng khi các phần tử là các khối. Với $n = m^k$, cắt các ma trận thành $m^2$ khối cỡ $m^{k-1}$ và áp dụng công thức một cách đệ quy. Chi phí thỏa mãn $C(0) = 1$ và
$$ C(k) \le r\, C(k-1) + s\, m^{2(k-1)}. $$
Vì $r \ge m^2$, điều này cho $C(k) \le (1 + sk)\, r^k = (1 + s \log_m n)\, n^{\log_m r}$. Các cỡ $n$ khác được bù thêm số không, nên chi phí là $O(n^{\tau + \varepsilon})$ với $\tau = \log_m r$ với mọi $\varepsilon > 0$.
:::

Điều này biến một câu hỏi về mọi cỡ $n$ thành một câu hỏi về hạng của các tensor cố định. Hạng của $\langle 2, 2, 2 \rangle$ đúng bằng 7 [@winograd1971]. Hạng của $\langle 3, 3, 3 \rangle$ chưa được biết, và một hạng bằng 21 hoặc nhỏ hơn sẽ vượt qua $\log_2 7$.

Các cận cho $\omega$ sau năm 1979 dùng các tensor là giới hạn của các tensor có hạng nhỏ, như tensor $t$ của @eq:tp-w-tensor. @fig:tp-omega-bounds cho thấy kỷ lục theo năm. Cận $\omega < 2.3755$ của Coppersmith và Winograd từ năm 1990 đứng vững hai mươi năm. Tính đến tháng 12 năm 2026, cận tốt nhất đã công bố là $\omega < 2.371339$, từ năm 2025 [@almanduan2025]. Với cùng phương pháp đó, các bản thảo năm 2026 chỉ hạ được các chữ số sau, chẳng hạn xuống $2.371177$ [@dupont2026]. Người ta phỏng đoán rằng $\omega = 2$. Hai bản thảo của OpenAI đưa ra những tuyên bố khác: $\omega \le \frac94$ trên $\mathbb{C}$, đề ngày 2 tháng 10 năm 2026 [@openai2026t], và $\omega = \frac94$ trên mọi trường, đề ngày 24 tháng 11 năm 2026 [@openai2026u]. Nếu tuyên bố thứ hai đúng thì giả thuyết sai. Vào lúc viết sách, chúng chưa được bình duyệt, và chương này không dùng đến chúng.

::: figure fig:tp-omega-bounds {fig=a2-tp-omega-bounds width=0.85}
Các cận trên cho $\omega$ theo năm công bố, từ $\log_2 7 \approx 2.807$ của Strassen năm 1969 tới $2.371339$ năm 2025. Mỗi chấm là một cận đã công bố, và đường bậc thang là cận tốt nhất trong các cận này tính đến mỗi năm. Cạnh dưới ở mức 2 là cận dưới, và đường nét đứt ở mức 3 là cách nhân phổ thông. Danh sách các bài báo nằm trong tệp dữ liệu cạnh chương trình vẽ hình.
:::

Các hằng số ẩn trong những cận này lớn đến mức các phương pháp đó chỉ có lợi với các ma trận lớn hơn rất nhiều so với mọi máy tính có thể chứa. Phương pháp Strassen là ngoại lệ, và nó phải trả giá về độ chính xác. Sai số làm tròn của nó chỉ bị chặn theo $\|A\|\,\|B\|$, nên một phần tử nhỏ của $AB$ có thể mất hết các chữ số của nó [@higham2002, Chapter 23]. Chương 14 quay lại với sai số của số dấu phẩy động.

::: check chk:tp-rank
1. Hãy tính $AB$ với $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và $B = \begin{bmatrix} 5 & 6 \\ 7 & 8 \end{bmatrix}$ bằng bảy tích của @prop:tp-strassen.
2. Một thuật toán nhân các ma trận $3 \times 3$ bằng 23 phép nhân sẽ cho cận trên nào cho $\omega$? Nó có tốt hơn $\log_2 7$ không?
3. Vì sao chứng minh của @thm:tp-rank-omega cần cho phép các phần tử của ma trận không giao hoán?
:::
