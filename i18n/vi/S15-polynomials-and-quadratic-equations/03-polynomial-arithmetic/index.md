---
title: "Cộng và nhân đa thức"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/index.md
source_hash: "c5956112"
translator: agent
reviewed_by: ""
---

Hãy lấy một tấm bìa dài 30 cm và rộng 20 cm. Cắt một hình vuông cạnh $x$ cm ở mỗi góc, rồi gấp bốn mép lên để tạo thành một chiếc hộp không nắp (@fig:poly-opening). Đáy hộp dài $30 - 2x$ cm và rộng $20 - 2x$ cm, và hộp cao $x$ cm. Vậy thể tích của nó tính bằng cm³ là
$$ V = x(30 - 2x)(20 - 2x). $$
Với $x = 1$, thể tích là $1 \cdot 28 \cdot 18 = 504$ cm³, và với $x = 5$, nó là $5 \cdot 20 \cdot 10 = 1000$ cm³. Cách cắt nào cho chiếc hộp lớn nhất?

::: figure fig:poly-opening {fig=s15-poly-opening width=1}
(a) Một tấm bìa 30 cm nhân 20 cm, với một hình vuông cạnh $x$ được cắt ở mỗi góc. Các đường nét đứt là các nếp gấp. (b) Chiếc hộp không nắp: đáy của nó là $30 - 2x$ nhân $20 - 2x$, và chiều cao của nó là $x$.
:::

Công thức cho $V$ là một tích của ba thừa số. Nếu ta nhân chúng ra, ta được
$$ V = 4x^3 - 100x^2 + 600x. $$
Đây là một đa thức: một tổng các hạng tử, mỗi hạng tử là một số nhân với một lũy thừa của $x$. Đa thức là đối tượng chính của cuốn sách này. Trong chương này ta gọi tên các phần của chúng, và ta học cách cộng, trừ và nhân chúng. Ta cũng thấy rằng một đa thức có tính chất giống như một số tự nhiên viết trong hệ thập phân.

::: note {for=teachers}
Chương này biến phần đại số của S11 thành một lí thuyết về các đa thức một biến. Học sinh đã biết cách thu gọn các hạng tử đồng dạng và khai triển một dấu ngoặc; ở đây các ý mới là bậc, hệ số cao nhất và dạng chuẩn, cùng hai sự kiện về bậc (@prop:poly-degree-sum và @prop:poly-degree-product). Các sự kiện này quay lại trong Chương 6, ở đó chúng cho thấy một phương trình bậc hai có nhiều nhất hai nghiệm. Mục 5 liên hệ các đa thức với giá trị theo vị trí; nó cũng là nguồn của các cách kiểm tra nhanh một phép khai triển. Các lỗi thường gặp là mất dấu trừ trong một phép trừ (@pit:poly-subtract), thiếu một hạng tử trong một tích (@pit:poly-missing-term), và niềm tin rằng một phép kiểm tra với một giá trị của $x$ chứng minh được một phép khai triển (@pit:poly-one-value).
:::

## Mục tiêu

Sau chương này bạn có thể:

1. cho biết một biểu thức có phải là đơn thức hoặc đa thức không, và tìm bậc, các hệ số và hệ số cao nhất của nó;
2. viết một đa thức ở dạng chuẩn, và tìm giá trị của nó tại một số cho trước;
3. cộng và trừ các đa thức, và cho biết điều gì xảy ra với bậc;
4. nhân các đa thức bằng phương pháp bảng, và chứng minh rằng bậc của một tích bằng tổng các bậc;
5. liên hệ một đa thức tại $x = 10$ với một số trong hệ thập phân, và kiểm tra một phép khai triển bằng các giá trị của $x$.

## Kiến thức cần có

Bạn cần các quy tắc tính lũy thừa với số mũ tự nhiên ở Chương 1, đặc biệt là $x^m x^n = x^{m+n}$. Từ phần đại số của S11, bạn cần các hạng tử, hệ số và hạng tử đồng dạng, tính chất phân phối, và phép khai triển một dấu ngoặc. Bạn cũng cần thay một số vào chỗ một chữ và tìm giá trị của một biểu thức.
