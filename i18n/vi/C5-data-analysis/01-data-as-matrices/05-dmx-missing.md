---
title: "Giá trị bị thiếu"
source: content/C5-data-analysis/01-data-as-matrices/05-dmx-missing.md
source_hash: "67ddf9af"
translator: agent
reviewed_by: ""
---

Các bảng thực tế đều có lỗ hổng. Trong 398 chiếc xe của Auto MPG, 6 chiếc không có mã lực trong tệp. Hai con chim cánh cụt thiếu cả bốn số đo, và 9 con nữa trong 342 con còn lại thiếu giới tính. Một phương pháp ma trận cần mọi phần tử, nên ta phải quyết định làm gì với các lỗ hổng, và lựa chọn đúng tùy thuộc vào lý do các giá trị bị thiếu.

## Vì sao giá trị bị thiếu

Cho $R \in \{0, 1\}^{n \times p}$ ghi lại các lỗ hổng, với $r_{ij} = 1$ khi $x_{ij}$ được quan sát. Hãy coi các hàng của $X$ và của $R$ là ngẫu nhiên. Tách $X$ thành phần quan sát được $X_{\mathrm{obs}}$ và phần bị thiếu $X_{\mathrm{mis}}$.

::: definition def:dmx-missing-mechanisms (Các cơ chế của dữ liệu bị thiếu) {lean="none: MAR đòi hỏi phân phối của R khi biết phần X_obs của dữ liệu mà chính R chọn ra, và Mathlib không có phân phối có điều kiện khi biết một phần ngẫu nhiên như vậy của một vectơ"}
Một bảng có **dữ liệu bị thiếu** có những phần tử không được quan sát, được ghi lại bởi $R$. Các giá trị

1. thiếu hoàn toàn ngẫu nhiên (MCAR) nếu phân phối của $R$ không phụ thuộc vào $X$;
2. thiếu ngẫu nhiên (MAR) nếu phân phối của $R$ khi biết $X$ chỉ phụ thuộc vào $X_{\mathrm{obs}}$;
3. thiếu không ngẫu nhiên (MNAR) trong trường hợp còn lại.
:::

Dưới MCAR, các hàng đầy đủ là một mẫu ngẫu nhiên của mọi hàng. Dưới MAR, khả năng một giá trị bị thiếu có thể phụ thuộc vào những giá trị khác mà ta thấy, chẳng hạn khối lượng của chiếc xe. Dưới MNAR, nó phụ thuộc vào chính giá trị bị thiếu, như khi những người uống nhiều rượu bỏ qua câu hỏi về rượu. Dữ liệu không thể phân biệt MAR với MNAR, vì phép kiểm định sẽ cần đến chính các giá trị bị thiếu.

## Các trường hợp đầy đủ

Lựa chọn đơn giản nhất là phân tích trường hợp đầy đủ: xóa mọi hàng có lỗ hổng. Khi đó Auto MPG còn 392 chiếc xe. Cách này không chệch dưới MCAR, nhưng nó lãng phí các phần tử khác của những hàng bị xóa.

6 chiếc xe không có mã lực không phải là một mẫu ngẫu nhiên. Khối lượng trung bình của chúng là 2503 lb, so với 2970 lb của cả 398 chiếc, và mức tiết kiệm nhiên liệu trung bình của chúng là 28.0 dặm trên một galông, so với 23.5. Mức tiết kiệm trung bình của 392 chiếc xe đầy đủ là 23.45, thấp hơn một chút so với của mọi chiếc xe. Ở đây hiệu số nhỏ vì chỉ mất 6 hàng, nhưng chiều của nó cho thấy các lỗ hổng không phải MCAR. Vì những chiếc xe nhẹ là những chiếc bị thiếu, các lỗ hổng có thể là MAR khi biết khối lượng.

## Điền khuyết bằng trung bình

Lựa chọn thứ hai điền mỗi lỗ hổng của một cột bằng trung bình của các giá trị quan sát được của cột. Cách này giữ lại mọi hàng, nhưng nó làm thay đổi độ phân tán.

::: proposition prop:dmx-mean-imputation (Điền khuyết bằng trung bình làm co phương sai)
Cho $x_1, \ldots, x_m$ là các giá trị quan sát được của một cột, với trung bình $\bar{x}_m$ và phương sai mẫu $s_m^2$, và cho $n - m$ phần tử còn lại bị thiếu, với $2 \le m < n$. Điền mỗi phần tử bị thiếu bằng $\bar{x}_m$. Cột đã điền có trung bình $\bar{x}_m$ và phương sai mẫu
$$ s_n^2 = \frac{m - 1}{n - 1} \, s_m^2 . $$
Nếu $s_m^2 > 0$ thì $s_n^2 < s_m^2$.
:::

::: proof
Cột đã điền có $m$ giá trị với tổng $m \bar{x}_m$ và $n - m$ giá trị bằng $\bar{x}_m$, nên tổng của nó là $n \bar{x}_m$ và trung bình của nó là $\bar{x}_m$. Các phần tử được điền có độ lệch 0 so với trung bình này, nên tổng bình phương các độ lệch là $\sum_{i \le m} (x_i - \bar{x}_m)^2 = (m - 1) s_m^2$. Chia cho $n - 1$ ta được công thức, và $m - 1 < n - 1$ cho bất đẳng thức khi $s_m^2 > 0$.
:::

::: lean prop:dmx-mean-imputation
:::

Với mã lực của Auto MPG, $m = 392$ và $n = 398$. Phương sai quan sát được là 1481.57, và sau khi sáu lỗ hổng được điền bằng trung bình 104.47, nó là $1481.57 \cdot 391/397 = 1459.18$. @fig:dmx-missing cho thấy những chiếc xe được điền rơi vào đâu.

::: figure fig:dmx-missing {fig=c5-dmx-missing width=0.85}
Mã lực theo khối lượng của 398 chiếc xe của Auto MPG. Sáu chiếc xe không có mã lực được điền bằng trung bình 104.47 và nằm trên đường nét đứt. Ba chiếc nhẹ nhất trong số đó, nặng 1835, 2046 và 2320 lb, nằm phía trên gần như mọi chiếc xe có khối lượng tương tự, nên các điểm được điền này nằm lệch khỏi đám mây điểm.
:::

Hệ số tương quan của mã lực và khối lượng giảm từ 0.8645 xuống 0.8606. Với 6 lỗ hổng trong 398 hàng, thiệt hại là nhỏ. Với nhiều lỗ hổng, điền khuyết bằng trung bình làm các khoảng tin cậy quá hẹp và các hệ số tương quan quá yếu, và @exr:dmx-mean-imputation chỉ ra rằng trung bình là giá trị điền hằng làm co phương sai nhiều nhất.

Một cách điền tốt hơn dùng các cột khác. Đường bình phương tối thiểu của mã lực theo khối lượng, khớp trên 392 chiếc xe đầy đủ, là $\widehat{\mathrm{hp}} = -12.18 + 0.03918 \cdot \mathrm{weight}$. Nó điền sáu lỗ hổng bằng 68.0, 100.5, 59.7, 101.6, 78.7 và 106.7, nên những chiếc Renault nhẹ nhận công suất thấp. Phép điền khuyết bằng hồi quy này đúng trung bình dưới MAR khi biết khối lượng. Nó vẫn đặt các điểm được điền trên một đường thẳng, nên nó cũng làm co độ phân tán. Chương 8 điền các lỗ hổng bằng EM, phương pháp tính đến điều này, và Chương 12 điền cả một ma trận có nhiều lỗ hổng từ giả thiết rằng nó có hạng thấp.

::: check chk:dmx-missing
1. Một cuộc khảo sát hỏi về thu nhập, và những người có thu nhập cao từ chối trả lời thường hơn. Đây là cơ chế nào?
2. Một cột có các giá trị quan sát được 2, 4, 6 và hai lỗ hổng. Hãy điền chúng bằng trung bình. Phương sai trước và sau là bao nhiêu?
3. Vì sao phân tích trường hợp đầy đủ có thể bị chệch dưới MAR?
:::
