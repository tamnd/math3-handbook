---
title: "Một niềm tin sai"
source: content/P5-information-theory/02-divergence-information/01-mutu-opening.md
source_hash: "0015afa2"
translator: agent
reviewed_by: ""
---

Một đồng xu ra mặt ngửa với xác suất $0.5$. Một người chơi tin rằng xác suất đó là $0.9$. Trước mỗi lần tung, anh ta chia toàn bộ số tiền của mình: một phần đặt vào mặt ngửa và phần còn lại đặt vào mặt sấp. Nhà cái trả lại gấp đôi số tiền đặt ở mặt xuất hiện. Niềm tin sai khiến anh ta mất bao nhiêu?

Một người chơi đặt phần $b$ vào mặt ngửa thì số tiền được nhân với $2b$ khi ra mặt ngửa và với $2(1 - b)$ khi ra mặt sấp. Vậy $100$ lần tung với $50$ mặt ngửa nhân số tiền đó với $(4b(1 - b))^{50}$. Với $b = 0.5$, tích này bằng $1$. Với $b = 0.9$, tích này là $0.36^{50}$, nhỏ hơn $10^{-22}$.

Lôgarit biến tích thành tổng. Trong một lần tung, mức thay đổi trung bình của $\log(\text{số tiền})$ là
$$ 0.5 \log(2 \cdot 0.9) + 0.5 \log(2 \cdot 0.1) = 0.5 \cdot 0.848 - 0.5 \cdot 2.322 = -0.737 . $$ {#eq:mutu-bet}
Vậy một người chơi làm theo niềm tin của mình mất trung bình $0.737$ lần gấp đôi số tiền ở mỗi lần tung. Sau $100$ lần tung với $50$ mặt ngửa, số tiền của anh ta được nhân với $2^{-73.7}$.

## Sai lầm theo chiều ngược lại

Bây giờ cho đồng xu có xác suất ra mặt ngửa $0.9$, và cho người chơi tin rằng đồng xu cân đối. Anh ta đặt một nửa vào mỗi mặt, và số tiền của anh ta không bao giờ thay đổi. Anh ta không mất gì, nhưng bỏ lỡ một khoản lãi. Một người chơi biết xác suất đúng đặt $0.9$ vào mặt ngửa. Mức thay đổi trung bình của người đó là
$$ 0.9 \log(2 \cdot 0.9) + 0.1 \log(2 \cdot 0.1) = 0.763 - 0.232 = 0.531 $$ {#eq:mutu-bet-two}
ở mỗi lần tung. Niềm tin sai có giá $0.531$ lần gấp đôi, chứ không phải $0.737$. Vậy hai sai lầm có giá khác nhau. Gần như chắc chắn về một điều sai thì tệ hơn là quá thận trọng.

Có phải $b = 0.9$ là lựa chọn tốt nhất khi xác suất là $0.9$? Với xác suất $a$ và tiền cược $b$, cả hai đều nằm giữa $0$ và $1$ và khác hai đầu mút, mức thay đổi trung bình là $1 + a \log b + (1 - a) \log(1 - b)$. Đạo hàm của biểu thức này theo $b$ có dấu của $\frac ab - \frac{1 - a}{1 - b}$, nên đạo hàm dương với $b < a$ và âm với $b > a$. Cách đặt cược tốt nhất là $b = a$. Do đó trong cả hai trò chơi trên, cái giá phải trả bằng mức thay đổi trung bình tốt nhất trừ đi mức thay đổi trung bình của người chơi:
$$ a \log \frac ab + (1 - a) \log \frac{1 - a}{1 - b} . $$ {#eq:mutu-cost}

## Cùng cái giá đó tính bằng câu hỏi

Cùng con số đó xuất hiện trong trò chơi câu hỏi của Chương 1. Ở đó, một chữ cái $x$ có xác suất $2^{-k}$ được tìm ra bằng $k$ câu hỏi có hoặc không. Giả sử một người tin vào phân phối $q = (\frac12, \frac14, \frac18, \frac1{16}, \frac1{64}, \frac1{64}, \frac1{64}, \frac1{64})$ trên tám chữ cái. Người đó hỏi lần lượt $1, 2, 3, 4, 6, 6, 6, 6$ câu cho các chữ cái này. Nếu $q$ đúng, thì người đó cần trung bình $2$ câu hỏi, bằng entropy của $q$.

Nhưng hãy cho cả tám chữ cái cùng một xác suất. Khi đó người ấy cần trung bình $\frac{34}8 = 4.25$ câu hỏi, trong khi một người chơi biết điều này chỉ cần ba câu. Niềm tin sai có giá $1.25$ câu hỏi cho mỗi chữ cái.

Ngược lại, nếu $q$ đúng và một người tin vào phân phối đều, thì người đó luôn hỏi $3$ câu, trong khi trung bình $2$ câu là đủ. Sai lầm này có giá $1$ câu hỏi. Một lần nữa hai chiều cho kết quả khác nhau.

Mục tiếp theo đặt tên cho cái giá này và chứng minh rằng nó không bao giờ âm. Phần còn lại của chương dùng nó cho ba loại câu hỏi. Một biến cho biết bao nhiêu về một biến khác, và bao nhiêu trong lượng thông tin đó còn lại sau nhiễu? Cần bao nhiêu mẫu để phân biệt hai phân phối? Ta nên chọn phân phối nào khi chỉ biết một vài trung bình của nó?

::: check chk:mutu-opening
1. Đồng xu ra mặt ngửa với xác suất $0.5$, và người chơi đặt cược như thể xác suất đó là $0.75$. Mức thay đổi trung bình của $\log(\text{số tiền})$ ở mỗi lần tung là bao nhiêu?
2. Người chơi của trò chơi thứ nhất lần nào cũng đặt toàn bộ số tiền vào mặt ngửa. Điều gì xảy ra với $\log(\text{số tiền})$, và @eq:mutu-cost có giá trị bằng bao nhiêu với $a = 0.5$ và $b = 1$?
:::
