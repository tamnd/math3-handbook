---
title: "Mở ở đâu"
source: content/C7-combinatorial-optimization/10-lp-rounding/07-lpro-facility.md
source_hash: "cd36d7b4"
translator: agent
reviewed_by: ""
---

Một chuỗi có sáu cửa hàng và muốn mở các kho hàng để cung cấp hàng cho chúng. Có ba địa điểm có thể dùng, và chi phí để mở chúng là 4, 2 và 4. Bảng cho các khoảng cách dọc theo đường phố của một thị trấn. Mỗi cửa hàng được cung cấp từ địa điểm mở gần nhất. Ta muốn tổng của các chi phí mở và mọi khoảng cách là nhỏ nhất.

| | Cửa hàng 1 | Cửa hàng 2 | Cửa hàng 3 | Cửa hàng 4 | Cửa hàng 5 | Cửa hàng 6 | Chi phí mở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Địa điểm 1 | 3 | 1 | 5 | 4 | 9 | 6 | 4 |
| Địa điểm 2 | 5 | 7 | 5 | 2 | 11 | 4 | 2 |
| Địa điểm 3 | 1 | 3 | 5 | 6 | 5 | 6 | 4 |

Có bảy tập địa điểm khác rỗng, nên bạn có thể thử tất cả. Tập tốt nhất mở các địa điểm 2 và 3 và có chi phí $6 + 20 = 26$.

::: definition def:lpro-facility (Bài toán đặt cơ sở phục vụ) {lean="none: Mathlib không có các bài toán đặt địa điểm"}
Cho các địa điểm $1, \dots, m$ với các chi phí mở $f_i \ge 0$, các khách hàng $1, \dots, n$, và các khoảng cách $d_{ij} \ge 0$, với $m, n \ge 1$. **Bài toán đặt cơ sở phục vụ** yêu cầu tìm một tập địa điểm khác rỗng $O$ làm cho tổng sau nhỏ nhất:
$$ \sum_{i \in O} f_i + \sum_{j=1}^{n} \min_{i \in O} d_{ij} . $$
Bài toán là *mêtric* nếu với mọi địa điểm $i, i'$ và mọi khách hàng $j, j'$ ta có
$$ d_{ij} \le d_{ij'} + d_{i'j'} + d_{i'j} . $$ {#eq:lpro-detour}
:::

Điều kiện này nói rằng một đường đi từ $j$ đến $i$ không dài hơn một đường vòng có ba phần: từ $j$ đến $i'$, quay lại $j'$, rồi đến $i$. Nếu các địa điểm và các khách hàng là các điểm của một [[metric-space|không gian mêtric]], thì điều kiện đúng theo bất đẳng thức tam giác. Không có điều kiện này, bài toán chứa bài toán phủ tập hợp, và không thể có tỉ số hằng số nào trừ khi P = NP (@exr:lpro-nonmetric).

## Các khách hàng trả tiền

Bài toán quy hoạch có một số $z_i$ cho “mở địa điểm $i$” và một số $x_{ij}$ cho “khách hàng $j$ đi đến $i$”:
$$ \min \sum_i f_i z_i + \sum_{i,j} d_{ij} x_{ij} \quad \text{với điều kiện} \quad \sum_i x_{ij} \ge 1 , \quad x_{ij} \le z_i , \quad x, z \ge 0 . $$ {#eq:lpro-facility-program}
Bài toán đối ngẫu có một số $\alpha_j$ cho mỗi khách hàng và một số $\beta_{ij}$ cho mỗi cặp:
$$ \max \sum_j \alpha_j \quad \text{với điều kiện} \quad \alpha_j - \beta_{ij} \le d_{ij} , \quad \sum_j \beta_{ij} \le f_i , \quad \alpha, \beta \ge 0 . $$ {#eq:lpro-facility-dual}
Hãy đọc nó như sau. Khách hàng $j$ trả tổng cộng $\alpha_j$. Một phần của số này, $d_{ij}$, là cho đường đi đến $i$, và phần còn lại $\beta_{ij}$ là một phần góp vào chi phí mở của $i$. Không địa điểm nào được thu nhiều hơn chi phí mở của nó.

::: algorithm alg:lpro-facility (Hai pha của Jain và Vazirani)
**Đầu vào.** Các chi phí mở $f_i \ge 0$ và các khoảng cách $d_{ij} \ge 0$.

**Đầu ra.** Một tập khác rỗng $O$ các địa điểm mở, và một nghiệm chấp nhận được $(\alpha, \beta)$ của @eq:lpro-facility-dual.

1. *Pha một.* Một đồng hồ bắt đầu từ 0. Mỗi khách hàng $j$ đều hoạt động, và $\alpha_j$ là thời gian. Khi thời gian lớn hơn $d_{ij}$, khách hàng $j$ trả $\beta_{ij} = \alpha_j - d_{ij}$ cho địa điểm $i$.
2. Nếu một địa điểm $i$ đã thu được $f_i$, thì nó *được trả đủ*. Khi đó mọi khách hàng đang hoạt động có $d_{ij}$ không lớn hơn thời gian hiện tại đều dừng lại, và $\alpha_j$ giữ cố định. Nếu thời gian đạt đến khoảng cách $d_{ij}$ từ một khách hàng đang hoạt động $j$ đến một địa điểm $i$ đã được trả đủ, thì khách hàng này cũng dừng lại. Trong cả hai trường hợp, $i$ là *nhân chứng* của $j$. Pha một kết thúc khi mọi khách hàng đã dừng.
3. *Pha hai.* Hai địa điểm được trả đủ có *xung đột* với nhau nếu một khách hàng nào đó đã trả một phần góp dương cho cả hai. Đi qua các địa điểm được trả đủ theo thứ tự mà chúng được trả đủ. Mở một địa điểm nếu nó không xung đột với một địa điểm đang mở.
4. Mỗi khách hàng đi đến địa điểm mở gần nhất.
:::

Có thể có nhiều sự kiện ở cùng một thời điểm. Ta xử lý lần lượt từng sự kiện, theo thứ tự bất kỳ.

::: example ex:lpro-six-shops (Sáu cửa hàng và ba địa điểm)
Ở thời điểm 4, cửa hàng 1 trả 1 cho địa điểm 1, và cửa hàng 2 trả 3 cho địa điểm này. Đó là toàn bộ chi phí 4. Cũng lúc đó, địa điểm 2 có đủ 2 từ cửa hàng 4, và địa điểm 3 có $3 + 1$ từ các cửa hàng 1 và 2. Vậy cả ba địa điểm được trả đủ ở thời điểm 4. Các cửa hàng 1, 2, 4 và 6 có một địa điểm ở khoảng cách nhiều nhất là 4, và chúng dừng lại. Các cửa hàng 3 và 5 đạt đến một địa điểm được trả đủ ở thời điểm 5. Ta được $\alpha = (4, 4, 5, 4, 5, 4)$ với tổng 26.

Các địa điểm 1 và 3 xung đột, vì các cửa hàng 1 và 2 đã trả tiền cho cả hai. Chương trình mở địa điểm 1 trước, rồi địa điểm 2, và từ chối địa điểm 3. Chi phí là $6 + 24 = 30$. Giá trị đối ngẫu 26 chứng minh rằng không phương án nào rẻ hơn 26, và các địa điểm 2 và 3 đạt được số này.
:::

Vì sao ta cần pha thứ hai? Nếu ta mở mọi địa điểm được trả đủ, thì cửa hàng 1 trả 1 và 3 cho hai địa điểm, và không còn gì cho đường đi của nó. Sau pha hai, mỗi khách hàng trả tiền cho nhiều nhất một địa điểm mở. Nhưng bây giờ một số khách hàng đã mất nhân chứng. Cửa hàng 5 dừng lại nhờ địa điểm 3, và địa điểm này đóng. Đường đi mới của nó dài bao nhiêu? @fig:lpro-facility cho thấy đường vòng. Nhân chứng 3 bị từ chối vì địa điểm 1, và cửa hàng 1 đã trả tiền cho cả hai. Vậy có một đường đi từ cửa hàng 5 đến địa điểm 3, từ đó đến cửa hàng 1, rồi đến địa điểm 1. Nó có độ dài $5 + 1 + 3 = 9$, và $9 \le 3 \alpha_5 = 15$.

::: figure fig:lpro-facility {fig=c7-lpro-facility width=0.98}
(a) Các phần góp ở thời điểm 4. Các cửa hàng 1 và 2 góp 1 và 3 cho địa điểm 1, và góp 3 và 1 cho địa điểm 3. Cả hai địa điểm thu đủ chi phí 4 của mình. (b) Đường vòng của cửa hàng 5 sau khi địa điểm 3 đóng. Ba phần dày có các độ dài 5, 1 và 3, và đường nét đứt đến địa điểm 1 không dài hơn 9.
:::

::: theorem thm:lpro-facility-location (Jain và Vazirani) {lean="none: phát biểu nói về một thuật toán; được các phép thử Go kiểm tra"}
Giả sử bài toán là mêtric. Khi đó @alg:lpro-facility trả về một tập khác rỗng $O$ và một nghiệm chấp nhận được $(\alpha, \beta)$ của @eq:lpro-facility-dual với
$$ \sum_{i \in O} f_i + \sum_{j} \min_{i \in O} d_{ij} \le 3 \sum_j \alpha_j \le 3L \le 3 \operatorname{opt} , $$
trong đó $L$ là giá trị của @eq:lpro-facility-program. Pha một có nhiều nhất $m + n$ sự kiện, và $O(mn(m + n))$ phép toán trên các số là đủ.
:::

::: proof
*Pha một.* Chừng nào một khách hàng còn hoạt động, nó trả ngày càng nhiều cho mọi địa điểm, và mọi chi phí đều hữu hạn. Vậy một địa điểm nào đó được trả đủ, và cuối cùng mỗi khách hàng đều dừng. Mỗi sự kiện làm cho một địa điểm được trả đủ hoặc làm cho một khách hàng dừng lại. Với một sự kiện, ta đi qua tất cả $mn$ cặp một số lần bị chặn bởi một hằng số.

*Nghiệm đối ngẫu.* Đặt $\beta_{ij} = \max \{0, \alpha_j - d_{ij}\}$ với $\alpha_j$ cuối cùng. Khi đó $\alpha_j - \beta_{ij} \le d_{ij}$. Gọi $t_i$ là thời điểm mà địa điểm $i$ được trả đủ. Ở thời điểm này, mọi khách hàng có $d_{ij} \le t_i$ đều đã dừng. Một khách hàng có $d_{ij} > t_i$ dừng ở thời điểm $d_{ij}$ hoặc trước đó, nên phần góp của khách hàng này là 0. Do đó $i$ thu được đúng $f_i$. Một địa điểm không bao giờ được trả đủ thì thu được nhiều nhất $f_i$. Vậy $(\alpha, \beta)$ chấp nhận được. Ta cũng đã chứng minh điều này: nếu $\beta_{ij} > 0$, thì $\alpha_j \le t_i$, với $i$ được trả đủ.

*Các khách hàng trả tiền cho một địa điểm mở.* Hai địa điểm mở không có người trả tiền chung. Vậy nếu $\beta_{ij} > 0$ với một $i \in O$ nào đó, thì $i$ này là duy nhất. Hãy cho $j$ đi đến $i$. Đường đi và phần góp tốn $d_{ij} + \beta_{ij} = \alpha_j$. Các phần góp này là tất cả những gì mà các địa điểm mở đã thu được, nên chúng trả đủ $\sum_{i \in O} f_i$.

*Các khách hàng còn lại.* Giả sử $j$ không trả tiền cho địa điểm mở nào, và gọi $i$ là nhân chứng của $j$. Khi đó $d_{ij} \le \alpha_j$ và $t_i \le \alpha_j$. Nếu $i \in O$, thì đường đi tốn nhiều nhất $\alpha_j$. Nếu $i \notin O$, thì $i$ xung đột với một $i' \in O$ nào đó, và có một khách hàng $j'$ có các phần góp dương cho cả hai. Vậy $d_{ij'} < \alpha_{j'}$ và $d_{i'j'} < \alpha_{j'}$. Ta đã thấy rằng $\alpha_{j'} \le t_i$, nên $\alpha_{j'} \le t_i \le \alpha_j$. Đường vòng @eq:lpro-detour, với tên của hai địa điểm đổi chỗ cho nhau, cho
$$ d_{i'j} \le d_{i'j'} + d_{ij'} + d_{ij} \le \alpha_{j'} + \alpha_{j'} + \alpha_j \le 3 \alpha_j . $$

*Tổng.* Một khách hàng thuộc loại thứ nhất gây ra chi phí $\alpha_j$, kể cả phần góp của khách hàng này vào chi phí mở, và một khách hàng thuộc loại thứ hai gây ra chi phí nhiều nhất $3 \alpha_j$. Địa điểm mở gần nhất ít nhất cũng tốt như vậy. Vậy ngay cả $3 \sum_{i \in O} f_i$ cộng với mọi đường đi cũng nhiều nhất là $3 \sum_j \alpha_j$. Có một địa điểm được trả đủ, và địa điểm đầu tiên theo thứ tự thì mở, nên $O$ khác rỗng. Đối ngẫu yếu cho phần còn lại.
:::

Một địa điểm có $f_i = 0$ được trả đủ ở thời điểm 0 và không có người trả tiền nào. Vậy nó không có xung đột nào, và nó luôn mở. Điều này hợp lý, vì việc mở nó không tốn gì. Nếu trước hết ta sắp xếp mọi khoảng cách, thì pha một chạy trong $O(mn \log (mn))$ bước [@jainvazirani2001].

::: check chk:lpro-facility
1. Hãy cho chương trình mở địa điểm 3 trước địa điểm 1. Khi đó những địa điểm nào mở, và chi phí là bao nhiêu?
2. Chứng minh dùng hai tính chất nào của tập $O$? Chứng minh có cần thứ tự trả đủ trong pha hai không?
3. Đổi khoảng cách từ cửa hàng 5 đến địa điểm 1 thành 100. Vì sao định lý không còn áp dụng được?
:::
