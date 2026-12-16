---
title: "Quy tắc nhân"
source: content/S21-counting-and-probability/01-multiplication-principle/02-mpr-product.md
source_hash: "2dd1bace"
translator: agent
reviewed_by: ""
---

Trong @ex:mpr-outfits, bảng có 4 hàng, mỗi hàng 3 bộ trang phục, và $4 \cdot 3 = 12$. Ở quán cà phê, cây có 2 nhánh, rồi 3 nhánh sau mỗi nhánh đó, rồi 2 nhánh sau mỗi nhánh tiếp theo, và $2 \cdot 3 \cdot 2 = 12$. Lần nào số đếm cũng là một tích. Trong mục này, ta chứng minh rằng điều đó luôn xảy ra khi mỗi lựa chọn có cùng số phương án, bất kể các lựa chọn trước là gì.

## Hai lựa chọn

@fig:mpr-grid cho thấy lý do khi có hai lựa chọn. Đặt các kết quả vào một hình chữ nhật gồm các chấm. Lựa chọn thứ nhất cho hàng, và lựa chọn thứ hai cho vị trí trong hàng.

::: figure fig:mpr-grid {fig=s21-mpr-grid width=0.8}
12 bộ trang phục của @ex:mpr-outfits dưới dạng một hình chữ nhật gồm các chấm. Mỗi hàng là một cái áo, và mỗi hàng có một chấm cho mỗi cái quần. Có 4 hàng, mỗi hàng 3 chấm.
:::

::: theorem thm:mpr-product (Quy tắc nhân)
Một công việc được làm qua hai bước. Bước thứ nhất có thể làm theo $m$ cách. Với mỗi cách làm bước thứ nhất, bước thứ hai có thể làm theo $n$ cách. Khi đó cả công việc có thể làm theo $m \cdot n$ cách.
:::

::: proof
Chia các cách làm cả công việc thành các nhóm theo bước thứ nhất. Có $m$ nhóm, mỗi nhóm ứng với một cách làm bước thứ nhất. Trong mỗi nhóm, bước thứ nhất cố định, và bước thứ hai có thể làm theo $n$ cách, nên mỗi nhóm có $n$ phần tử. Hai nhóm khác nhau không có phần tử chung, vì bước thứ nhất của chúng khác nhau. Vậy tổng số là $n + n + \dots + n$ với $m$ số hạng, tức là $m \cdot n$.
:::

Quy tắc này là **quy tắc nhân**. Điều kiện của nó nói “với mỗi cách làm bước thứ nhất”. Các phương án của bước thứ hai có thể thay đổi theo bước thứ nhất, như với các tấm thẻ của Mai, nhưng số phương án phải giữ nguyên.

## Nhiều hơn hai lựa chọn

::: corollary cor:mpr-steps (Nhiều bước)
Một công việc được làm qua $k$ bước. Bước thứ nhất có thể làm theo $n_1$ cách. Với mỗi cách làm các bước trước, bước $j$ có thể làm theo $n_j$ cách, với $j = 2, \dots, k$. Khi đó cả công việc có thể làm theo $n_1 \cdot n_2 \cdots n_k$ cách.
:::

::: proof
Ta quy nạp theo $k$, như ở S20. Với $k = 1$, không có gì phải chứng minh. Giả sử phát biểu đúng với $k$ bước, và xét một công việc gồm $k + 1$ bước. Coi $k$ bước đầu là một bước. Theo phát biểu cho $k$ bước, bước này có thể làm theo $n_1 \cdots n_k$ cách. Với mỗi cách đó, bước cuối có thể làm theo $n_{k+1}$ cách. Theo @thm:mpr-product, công việc có thể làm theo $(n_1 \cdots n_k) \cdot n_{k+1}$ cách.
:::

::: example ex:mpr-codes (Mã số của một cánh cửa)
Một ổ khóa cửa mở bằng một mã gồm 3 chữ số, chẳng hạn 095 hoặc 777. Mỗi chữ số có thể là bất kỳ chữ số nào trong 10 chữ số từ 0 đến 9, nên mã có thể chọn theo $10 \cdot 10 \cdot 10 = 1000$ cách. Đó là các số từ 000 đến 999.

Nếu ba chữ số phải khác nhau, chữ số thứ nhất có 10 phương án, chữ số thứ hai có 9 phương án và chữ số thứ ba có 8 phương án. Với mỗi cách chọn các chữ số trước, số phương án là như nhau, dù bản thân các phương án thay đổi. Vậy có $10 \cdot 9 \cdot 8 = 720$ mã.
:::

::: example ex:mpr-three-digit (Các số có ba chữ số khác nhau)
Có bao nhiêu số tự nhiên từ 100 đến 999 có ba chữ số khác nhau?

Chữ số thứ nhất không thể là 0, nên nó có 9 phương án. Chữ số thứ hai có thể là 0 nhưng phải khác chữ số thứ nhất: 9 phương án. Chữ số thứ ba phải khác cả hai: 8 phương án. Vậy có $9 \cdot 9 \cdot 8 = 648$ số như vậy.
:::

Hãy bắt đầu bằng bước có điều kiện chặt nhất. Trong @ex:mpr-three-digit, chữ số thứ nhất không thể là 0. Nếu ta bắt đầu từ chữ số cuối, số phương án cho chữ số thứ nhất sẽ phụ thuộc vào việc chữ số cuối có bằng 0 hay không, và không áp dụng trực tiếp quy tắc nhân được.

::: pitfall pit:mpr-depends (Số phương án phụ thuộc vào một bước trước)
Có bao nhiêu số chẵn từ 100 đến 999 có ba chữ số khác nhau? Tom nói: “Chữ số cuối có 5 phương án: 0, 2, 4, 6 hoặc 8. Khi đó chữ số đầu có 8 phương án, khác 0 và khác chữ số cuối, và chữ số giữa có 8 phương án. Vậy có $5 \cdot 8 \cdot 8 = 320$ số.” Nhưng khi chữ số cuối là 0, chữ số đầu có 9 phương án, không phải 8. Số phương án phụ thuộc vào bước trước, nên tích này sai. Mục tiếp theo chỉ cách chia phép đếm thành các trường hợp. Số đếm đúng là 328.
:::

::: check chk:mpr-product
1. Một thực đơn có 5 món khai vị, 4 món chính và 3 món tráng miệng. Có bao nhiêu bữa ăn ba món?
2. Có bao nhiêu mã gồm 4 chữ số? Bao nhiêu mã trong số đó có bốn chữ số khác nhau?
3. Một lớp 25 học sinh có bao nhiêu cách chọn một lớp trưởng và một lớp phó, nếu đó phải là hai học sinh khác nhau?
4. Giải thích vì sao số đếm ở @ex:mpr-games không phải là một tích.
:::
