---
title: Đáp án bài kiểm tra
source: content/D5-coding-theory/99-back/01-d5-answers.md
source_hash: "7685e8d9"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d5-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của A1, A2, A4, A5, D1 hoặc D2 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Tổng của hai hàng đầu là 1011100, chính là hàng thứ ba. Hai hàng đầu khác nhau và khác không, nên trên $\mathbb{F}_2$ chúng độc lập tuyến tính. Hạng là 2. (A1, Mục 2.3.)
2. Ma trận có 7 cột và hạng 2, nên không gian null của nó có số chiều $7 - 2 = 5$. Một không gian số chiều 5 trên $\mathbb{F}_2$ có $2^5 = 32$ vectơ. (A1, Mục 6.3 và 4.7.)
3. Cả hai từ đều có số 1 ở các vị trí 2, 4 và 7. Vậy tổng các tích là 3, bằng 1 theo modulo 2. (A1, Mục 4.7.)
4. Các phiếm hàm bằng không trên $U$ tạo thành linh hóa tử của $U$, có số chiều $7 - 3 = 4$. Vậy có $2^4 = 16$ phiếm hàm như thế. (A2, Mục 3.4.)
5. Thương là $x^4 + x^2 + x + 1$ và số dư là 0. Kiểm tra: $(x^3 + x + 1)(x^4 + x^2 + x + 1) = x^7 + 1$, vì mỗi lũy thừa khác của $x$ xuất hiện hai lần. Trên $\mathbb{F}_2$, $x^7 + 1 = x^7 - 1$. (A4, Mục 5.2.)
6. Phép chia thứ nhất là $a = (x + 1)b + (x^2 + x)$. Phép chia thứ hai là $b = (x + 1)(x^2 + x) + (x + 1)$. Phép chia thứ ba là $x^2 + x = x(x + 1)$ với số dư 0. Vậy ước chung lớn nhất là $x + 1$. Đi ngược lại, $x + 1 = b + (x + 1)(x^2 + x)$ và $x^2 + x = a + (x + 1)b$. Vậy $x + 1 = (x + 1)a + (1 + (x + 1)^2)b = (x + 1)a + x^2 b$. (A4, Mục 4.3.)
7. Trên $\mathbb{F}_2$, $x^3 - 1 = (x + 1)(x^2 + x + 1)$, và hai nhân tử này bất khả quy và khác nhau. Vậy vành này đẳng cấu với $\mathbb{F}_2 \times \mathbb{F}_4$. Trong một trường, $e^2 = e$ chỉ đúng với 0 và 1, nên trong tích có $2 \cdot 2 = 4$ phần tử như vậy. Trong vành, chúng là $0$, $1$, $x^2 + x$ và $x^2 + x + 1$. Một cặp khả nghịch khi cả hai thành phần khác không, nên có $1 \cdot 3 = 3$ phần tử khả nghịch: $1$, $x$ và $x^2$. (A4, Mục 7.2.)
8. Một đa thức bậc 3 là tích của hai đa thức bậc nhỏ hơn thì có một nhân tử bậc 1, do đó có một nghiệm. Các giá trị của $x^3 + x + 1$ tại 0 và 1 đều bằng 1, nên nó không có nghiệm và là bất khả quy. Ở bậc 4, phép thử này không đủ: $x^4 + x^2 + 1 = (x^2 + x + 1)^2$ không có nghiệm nhưng không bất khả quy. (A4, Mục 6.1.)
9. Nhóm $\mathbb{F}_{16}^\times$ là nhóm cyclic có 15 phần tử, nên $g$ có cấp 15. Các lũy thừa $g^k$ với $k$ nguyên tố cùng nhau với 15 là các phần tử sinh, và có $\varphi(15) = 8$ phần tử sinh. Cấp của $g^6$ là $15/\gcd(15, 6) = 5$. (A5, Mục 5.3.)
10. Trường $\mathbb{F}_{64}$ có $2^6$ phần tử, và với mỗi ước $d$ của 6 nó có đúng một trường con có $2^d$ phần tử. Các trường con là $\mathbb{F}_2$, $\mathbb{F}_4$, $\mathbb{F}_8$ và $\mathbb{F}_{64}$. Lưu ý rằng $\mathbb{F}_{16}$ và $\mathbb{F}_{32}$ không nằm trong số đó. (A5, Mục 5.4.)
11. Ở đặc số 3, $(a + bi)^3 = a^3 + b^3 i^3 = a + b i^3$, vì $a^3 = a$ và $b^3 = b$ trong $\mathbb{F}_3$. Ở đây $i^3 = -i$, nên $a + bi$ chuyển thành $a - bi$. Ánh xạ cố định $a + bi$ khi $b = -b$, tức là khi $b = 0$. Các phần tử được cố định là các phần tử của $\mathbb{F}_3$. (A5, Mục 5.5.)
12. Hai từ khác nhau ở hai vị trí, và mỗi cạnh đổi một vị trí, nên khoảng cách là 2. Bước đầu tiên đổi vị trí 1 hoặc vị trí 2, nên có 2 đường đi ngắn nhất, qua 100 và qua 010. Khoảng cách lớn nhất là 3, chẳng hạn từ 000 đến 111. (D1, Mục 9.4 và 10.3.)
13. Mỗi cạnh có một đầu bên trái, nên có $12 \cdot 3 = 36$ cạnh. Mỗi cạnh cũng có một đầu bên phải, nên có $36/4 = 9$ đỉnh bên phải. (D1, Mục 9.4.)
14. Chọn hai vectơ độc lập tuyến tính theo thứ tự: $15$ cách chọn cho vectơ thứ nhất và $16 - 2 = 14$ cách cho vectơ thứ hai. Mỗi không gian con số chiều 2 có $3 \cdot 2 = 6$ cơ sở có thứ tự như vậy. Vậy có $15 \cdot 14/6 = 35$ không gian con. Đây là hệ số nhị thức Gauss $\binom{4}{2}_q$ tại $q = 2$. (D2, Mục 4.4.)
15. Có $(2^4 - 2^2)/4 = 3$ đa thức: $x^4 + x + 1$, $x^4 + x^3 + 1$ và $x^4 + x^3 + x^2 + x + 1$. Để kiểm tra danh sách, lưu ý rằng một đa thức không có nghiệm có hệ số tự do bằng 1 và có một số lẻ các hạng tử. Bốn đa thức bậc 4 có cả hai tính chất này, và đa thức thứ tư là $(x^2 + x + 1)^2 = x^4 + x^2 + 1$. (D2, Mục 9.6, và A4, Mục 6.4.)
