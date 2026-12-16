---
title: Ghi chú
source: content/S21-counting-and-probability/09-independent-events/notes.md
source_hash: "5117b611"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mùa hè năm 1654, Blaise Pascal và Pierre de Fermat viết cho nhau năm lá thư về các trò chơi may rủi [@oconnor1996p]. Một trong các bài toán là tìm xem phải gieo một cặp xúc xắc bao nhiêu lần để có thể trông đợi hai mặt 6. Trong một lá thư gửi Fermat tháng 7 năm 1654, Pascal kể câu chuyện của de Méré [@fermat1679, p. 181]. De Méré biết rằng ra một mặt 6 với một con xúc xắc trong 4 lần gieo có lợi thế 671 so với 625. Ông cũng biết rằng ra hai mặt 6 với hai con xúc xắc trong 24 lần gieo là bất lợi, mặc dù 24 so với 36 bằng 4 so với 6. Theo lời Pascal, đây là điều gây phẫn nộ lớn của ông: nó khiến ông nói rằng các mệnh đề không bất biến và số học tự mâu thuẫn [@fermat1679, p. 181]. Các số 671 và 625 là tử số của $1 - \left(\frac{5}{6}\right)^4$ và của $\left(\frac{5}{6}\right)^4$, trên mẫu số 1296.

Abraham de Moivre đưa ra các định nghĩa bằng lời trong phần Giới thiệu của cuốn Doctrine of Chances [@demoivre1738]. Với ông, hai biến cố là độc lập “khi chúng không có mối liên hệ nào với nhau”. Khi đó “việc một biến cố xảy ra không thúc đẩy cũng không cản trở việc biến cố kia xảy ra”. Các biến cố phụ thuộc là những biến cố mà “xác suất xảy ra của một biến cố bị thay đổi bởi việc biến cố kia xảy ra”. Sau đó ông nhân xác suất của các biến cố độc lập, như trong @sec:idp-repeat.

Andrey Kolmogorov đưa ra định nghĩa bằng quy tắc tích, cho hai biến cố và cho một số hữu hạn bất kỳ các biến cố, trong cuốn sách năm 1933 của ông đặt xác suất trên các tiên đề [@kolmogorov1933]. Đây là @def:idp-independent và @def:idp-mutual.

## Đi tiếp đến đâu

Chương 10 dùng xác suất có điều kiện để đảo ngược tin tức, và xét nghiệm y khoa ở đó giả thiết rằng kết quả xét nghiệm phụ thuộc vào bệnh, nên hai biến cố được chủ ý chọn là phụ thuộc. Chương 12 đếm các đường đi của một cây gồm $n$ phép thử độc lập, như trong @ex:idp-three-shots, và tìm ra phân phối nhị thức. Trong P1, định nghĩa của @def:idp-mutual là nền tảng của tính độc lập cho mọi không gian xác suất, cùng quy tắc tích đó định nghĩa các biến ngẫu nhiên độc lập, và các phép thử độc lập trở thành các không gian tích.

## Các sách khác

Grinstead và Snell trình bày các biến cố độc lập trong chương về xác suất có điều kiện của họ, với nhiều bài tập [@grinstead1997]. Blitzstein và Hwang đưa ra tính độc lập của các biến cố trong Chương 2, với lời cảnh báo rằng độc lập từng đôi là chưa đủ [@blitzstein2019]. Feller trình bày xác suất có điều kiện và tính độc lập trong Chương V, và các phép thử độc lập lặp lại sau đó [@feller1968].
