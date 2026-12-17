---
title: Các tứ phân vị
source: content/S13-data-and-chance/04-range-quartiles/02-spr-quartiles.md
source_hash: "210152b2"
translator: agent
reviewed_by: ""
---

Số trung vị cắt dữ liệu đã sắp xếp thành hai nửa. Nếu ta lại cắt mỗi nửa tại số trung vị của chính nó, ta được bốn phần, mỗi phần có số giá trị gần bằng nhau. Hai vết cắt mới là các tứ phân vị. Cùng với số trung vị, chúng cho thấy một phần tư dưới, nửa ở giữa và một phần tư trên của dữ liệu nằm ở đâu.

## Số trung vị của các nửa

::: definition def:spr-quartiles (Tứ phân vị dưới và tứ phân vị trên) {lean="none: the school rule for quartiles as the medians of the lower and upper halves of data in order, with the median left out of both halves when the number of values is odd"}
Sắp xếp $n$ giá trị theo thứ tự. Nửa dưới là $\dfrac{n}{2}$ giá trị đầu tiên khi $n$ chẵn, và $\dfrac{n - 1}{2}$ giá trị đầu tiên khi $n$ lẻ. Nửa trên là cùng số giá trị đó ở cuối. Khi $n$ lẻ, giá trị ở giữa không thuộc nửa nào. Tứ phân vị dưới là số trung vị của nửa dưới, và tứ phân vị trên là số trung vị của nửa trên. Gộp lại, chúng là các **tứ phân vị** của dữ liệu.
:::

@fig:spr-quartiles cho thấy cả hai trường hợp. Với 11 giá trị, số trung vị là giá trị thứ sáu, 10. Nửa dưới là 3, 5, 6, 8, 9, với số trung vị 6, và nửa trên là 12, 13, 15, 18, 20, với số trung vị 15. Với 10 giá trị, mỗi nửa có 5 giá trị, và các tứ phân vị là 5 và 13.

::: figure fig:spr-quartiles {fig=s13-spr-quartiles width=1}
Các tứ phân vị của dữ liệu đã sắp xếp. (a) 11 giá trị: số trung vị 10 bị bỏ ra khỏi cả hai nửa, và các tứ phân vị là 6 và 15. (b) 10 giá trị: số trung vị 9 nằm giữa hai nửa, và các tứ phân vị là 5 và 13.
:::

Ta viết tứ phân vị dưới là $Q_1$ và tứ phân vị trên là $Q_3$. Số trung vị ở giữa, và đôi khi được viết là $Q_2$. Các tên này là viết tắt của “tứ phân vị thứ nhất” và “tứ phân vị thứ ba”.

::: proposition prop:spr-order (Năm con số được sắp theo thứ tự)
Với mọi bộ dữ liệu, giá trị nhỏ nhất $\leq Q_1 \leq$ số trung vị $\leq Q_3 \leq$ giá trị lớn nhất.
:::

::: proof
Mỗi giá trị của nửa dưới đều lớn hơn hoặc bằng giá trị nhỏ nhất của dữ liệu. Số trung vị của các số đều lớn hơn hoặc bằng $a$ thì cũng lớn hơn hoặc bằng $a$, vì nó là một trong các số đó hoặc là số trung bình cộng của hai số trong đó. Vậy $Q_1$ lớn hơn hoặc bằng giá trị nhỏ nhất. Mỗi giá trị của nửa dưới đứng tại hoặc trước vị trí ở giữa của dữ liệu, nên nó nhỏ hơn hoặc bằng số trung vị. Tương tự, $Q_1$, số trung vị của các giá trị này, nhỏ hơn hoặc bằng số trung vị của dữ liệu. Cùng những lý do đó, với nửa trên, cho số trung vị $\leq Q_3 \leq$ giá trị lớn nhất.
:::

::: example ex:spr-homework (Các tứ phân vị của thời gian làm bài tập về nhà)
Mười hai học sinh ghi lại số phút làm bài tập về nhà tối qua: 31, 25, 44, 20, 35, 28, 40, 22, 33, 27, 37, 30. Tìm các tứ phân vị.

Bước 1. Sắp xếp các giá trị theo thứ tự: 20, 22, 25, 27, 28, 30, 31, 33, 35, 37, 40, 44.

Bước 2. Có 12 giá trị, nên số trung vị là số trung bình cộng của giá trị thứ sáu và thứ bảy: $(30 + 31) \div 2 = 30.5$.

Bước 3. Nửa dưới là 20, 22, 25, 27, 28, 30. Số trung vị của nó là $(25 + 27) \div 2 = 26$, nên $Q_1 = 26$.

Bước 4. Nửa trên là 31, 33, 35, 37, 40, 44. Số trung vị của nó là $(35 + 37) \div 2 = 36$, nên $Q_3 = 36$.
:::

Khoảng một phần tư số học sinh làm bài ít hơn 26 phút, và khoảng một phần tư làm bài nhiều hơn 36 phút. Nửa ở giữa làm bài từ 26 đến 36 phút.

Máy tính cầm tay, bảng tính và các sách khác dùng những quy tắc hơi khác nhau cho các tứ phân vị. Ví dụ, một số cách đưa số trung vị vào cả hai nửa khi $n$ lẻ. Với dữ liệu nhỏ, các câu trả lời có thể khác nhau một chút. Với dữ liệu lớn, chúng gần nhau. Trong cuốn sách này, ta luôn dùng quy tắc của định nghĩa.

::: example ex:spr-not-quarter-points (Một phản ví dụ: các điểm chia bốn của khoảng biến thiên)
Ben cắt khoảng của thời gian làm bài tập, từ 20 đến 44, thành bốn phần bằng nhau, tại 26, 32 và 38. Bạn ấy gọi 26 và 38 là các tứ phân vị. Nhưng các tứ phân vị đếm các giá trị: một phần tư dữ liệu nằm dưới $Q_1$. Các điểm của Ben đo độ dài trên trục số. Ở đây tứ phân vị trên thật là 36, không phải 38, và số trung vị là 30.5, không phải 32.
:::

::: pitfall pit:spr-median-in-half (Số trung vị nằm trong một nửa)
Với 11 giá trị, Sam đưa số trung vị 10 vào cả hai nửa ở @fig:spr-quartiles (a). Nửa dưới của bạn ấy là 3, 5, 6, 8, 9, 10, với số trung vị 7, nên bạn ấy được $Q_1 = 7$. Trong cuốn sách này, giá trị ở giữa của một danh sách lẻ không thuộc nửa nào, và $Q_1 = 6$.
:::

::: check chk:spr-quartiles
1. Tìm số trung vị và các tứ phân vị của 4, 7, 8, 10, 12, 15, 16, 19.
2. Tìm số trung vị và các tứ phân vị của 2, 3, 3, 5, 6, 8, 9, 11, 14.
3. Tứ phân vị dưới có thể bằng số trung vị không? Hãy cho một ví dụ.
4. Khoảng bao nhiêu phần của dữ liệu nằm giữa hai tứ phân vị?
:::
