---
title: Lôgarit của một tích
source: content/S18-exponentials-and-logarithms/08-laws-of-logarithms/01-logl-product.md
source_hash: "639ee54d"
translator: agent
reviewed_by: ""
---

Ở phần mở đầu ta đã nhân 512 với 4096 bằng cách cộng các số mũ của chúng. Theo ngôn ngữ lôgarit, $\log_2 512 = 9$ và $\log_2 4096 = 12$, và lôgarit của tích là $21 = 9 + 12$. Vậy lôgarit của tích bằng tổng các lôgarit. Trong mục này ta chứng minh rằng điều đó luôn đúng.

## Hai thế giới

Hãy hình dung hai thế giới đặt cạnh nhau. Trong thế giới của các số, ta nhân. Trong thế giới của các số mũ, ta cộng. Hàm số $y \mapsto b^y$ đưa ta từ các số mũ sang các số, và lôgarit $x \mapsto \log_b x$ đưa ta trở lại. Quy tắc $b^m \cdot b^n = b^{m+n}$ nói rằng một phép cộng trong thế giới của các số mũ trở thành một phép nhân trong thế giới của các số. @fig:logl-bridge cho thấy hai thế giới với cơ số 2.

::: figure fig:logl-bridge {fig=s18-logl-bridge width=0.9}
Hai thế giới với cơ số 2. Ở dưới là các số mũ 3 và 5 và tổng 8 của chúng. Ở trên là các số $2^3 = 8$ và $2^5 = 32$ và tích $256 = 2^8$ của chúng. Các mũi tên đi lên là các lũy thừa của 2, và các mũi tên đi xuống là các lôgarit cơ số 2. Cộng ở dưới ứng với nhân ở trên.
:::

Lôgarit đi theo chiều ngược lại, nên nó phải biến tích thành tổng. Đây là phát biểu chính xác.

::: theorem thm:logl-product (Quy tắc tích)
Cho $b > 0$ với $b \ne 1$, và cho $x > 0$ và $y > 0$. Khi đó
$$ \log_b (xy) = \log_b x + \log_b y. $$
:::

::: proof
Đặt $m = \log_b x$ và $n = \log_b y$. Theo định nghĩa của lôgarit, $b^m = x$ và $b^n = y$. Theo quy tắc nhân hai lũy thừa với số mũ thực (@thm:rexp-laws),
$$ xy = b^m \cdot b^n = b^{m + n}. $$
Vậy $m + n$ là số mũ cho ra $xy$ từ cơ số $b$. Theo định nghĩa của lôgarit, $\log_b (xy) = m + n = \log_b x + \log_b y$.
:::

Chứng minh chỉ dùng hai điều: định nghĩa của lôgarit, và một quy tắc tính lũy thừa. Đây là khuôn mẫu của mọi chứng minh trong chương này. Mỗi quy tắc lôgarit là một quy tắc tính lũy thừa nhìn từ thế giới bên kia.

::: example ex:logl-product-check (Kiểm tra bằng số)
Kiểm tra quy tắc tích với $\log_3 (9 \cdot 27)$.

Ở vế trái, $9 \cdot 27 = 243 = 3^5$, nên $\log_3 243 = 5$. Ở vế phải, $\log_3 9 = 2$ và $\log_3 27 = 3$, và $2 + 3 = 5$. Cả hai vế đều bằng 5.
:::

## Quy tắc với ba thừa số trở lên

Quy tắc tích đúng với nhiều hơn hai thừa số. Với ba thừa số dương,
$$ \log_b (xyz) = \log_b (xy) + \log_b z = \log_b x + \log_b y + \log_b z. $$
Ta đã dùng quy tắc hai lần, trước hết cho các thừa số $xy$ và $z$, rồi cho $x$ và $y$. Cũng vậy, lôgarit của một tích $k$ thừa số dương bằng tổng $k$ lôgarit của chúng.

::: example ex:logl-split (Tách một số)
Cho $\log 2 \approx 0.3010$ và $\log 3 \approx 0.4771$, hãy tìm $\log 6$, $\log 18$ và $\log 600$ mà không dùng máy tính.

Ta tách mỗi số thành các thừa số đã biết lôgarit. Vì $6 = 2 \cdot 3$, $\log 6 \approx 0.3010 + 0.4771 = 0.7781$. Vì $18 = 2 \cdot 3 \cdot 3$, $\log 18 \approx 0.3010 + 2 \cdot 0.4771 = 1.2552$. Vì $600 = 6 \cdot 100$ và $\log 100 = 2$, $\log 600 \approx 2.7781$.
:::

Ví dụ cuối cho thấy một tính chất của lôgarit thập phân. Nhân một số với 10 làm lôgarit của nó tăng thêm 1, vì $\log 10 = 1$. Vậy các số 6, 60, 600 và 6000 có các lôgarit $0.7781$, $1.7781$, $2.7781$ và $3.7781$. Chỉ phần nguyên thay đổi. @sec:logl-tables dùng tính chất này cho các bảng lôgarit.

## Một cái thước biết nhân

@fig:logl-ruler cho thấy một cái thước trên đó mỗi số $x$ nằm ở khoảng cách $\log x$ tính từ đầu bên trái, với 10 cm cho lôgarit bằng 1. Số 1 nằm ở 0, vì $\log 1 = 0$. Số 2 nằm ở 3,01 cm, và số 3 ở 4,77 cm. Theo quy tắc tích, khoảng cách của 6 bằng tổng hai khoảng cách này. Vậy trên cái thước này ta nhân hai số bằng cách đặt nối tiếp hai độ dài.

::: figure fig:logl-ruler {fig=s18-logl-ruler width=1}
Một cái thước có thang lôgarit từ 1 đến 10. Mỗi số $x$ nằm ở khoảng cách $10 \log x$ cm tính từ vạch 1. Độ dài từ 1 đến 2 và độ dài từ 1 đến 3 gộp lại cho độ dài từ 1 đến 6, vì $\log 2 + \log 3 = \log 6$.
:::

Các vạch trên cái thước này không cách đều nhau. Khoảng từ 1 đến 2 rộng hơn khoảng từ 9 đến 10. Nhưng các tỉ số bằng nhau có các khoảng bằng nhau: khoảng từ 1 đến 2, từ 2 đến 4 và từ 4 đến 8 đều bằng nhau, 3,01 cm, vì mỗi bước nhân với 2. Chương 11 dùng những thang kiểu này cho âm thanh và cho động đất.

## Lôgarit của 1 và của một nghịch đảo

Hai trường hợp đặc biệt suy ra từ quy tắc tích. Vì $b^0 = 1$, ta có $\log_b 1 = 0$. Bây giờ lấy $y = \frac{1}{x}$ trong quy tắc tích:
$$ \log_b x + \log_b \frac{1}{x} = \log_b \left(x \cdot \frac{1}{x}\right) = \log_b 1 = 0. $$

::: proposition prop:logl-reciprocal (Lôgarit của một nghịch đảo)
Cho $b > 0$ với $b \ne 1$, và cho $x > 0$. Khi đó $\log_b \dfrac{1}{x} = -\log_b x$.
:::

::: proof
Phép tính ở trên cho $\log_b x + \log_b \frac{1}{x} = 0$. Trừ $\log_b x$ ở cả hai vế.
:::

Vậy $\log_2 \frac{1}{8} = -3$ và $\log 0.01 = -2$. Một số nằm giữa 0 và 1 có lôgarit âm khi cơ số lớn hơn 1, vì nghịch đảo của nó lớn hơn 1 và có lôgarit dương.

::: check chk:logl-product
1. Kiểm tra quy tắc tích với $\log_2 (16 \cdot 32)$.
2. Cho $\log 2 \approx 0.3010$ và $\log 3 \approx 0.4771$, hãy tìm $\log 12$ và $\log 0.5$.
3. Viết $\log_5 4 + \log_5 6.25$ thành một số tự nhiên.
4. Trên cái thước của @fig:logl-ruler, vạch 4 cách vạch 1 bao xa? Vì sao nó xa gấp đôi vạch 2?
:::
