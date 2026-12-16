---
title: Ghi chú
source: content/S21-counting-and-probability/08-given-information/notes.md
source_hash: "945d7f79"
translator: agent
reviewed_by: ""
---

## Lịch sử

Abraham de Moivre phát biểu công thức nhân trong phần Giới thiệu của cuốn Doctrine of Chances [@demoivre1738]. Ông gọi hai biến cố là phụ thuộc khi xác suất của một biến cố bị thay đổi bởi việc biến cố kia xảy ra. Ví dụ của ông lấy hai lá bài từ 13 lá bài cùng một chất: lá át trước, với xác suất $\frac{1}{13}$, rồi đến lá 2, với xác suất $\frac{1}{12}$ khi lá át đã được lấy ra. Ông kết luận rằng xác suất của hai biến cố phụ thuộc là xác suất của biến cố thứ nhất nhân với xác suất của biến cố thứ hai, “khi biến cố thứ nhất đã được coi như đã xảy ra”. Quy tắc này mở rộng cho số biến cố bất kỳ.

Thomas Bayes đưa ra cùng quy tắc đó trong Mệnh đề 3 của bài tiểu luận của ông, được công bố sau khi ông mất trên tạp chí Philosophical Transactions [@bayes1763, p. 378]. Mệnh đề 5 của ông là định nghĩa của chương này bằng lời. Cho biến cố thứ hai có xác suất $P(B)$, và cả hai biến cố cùng xảy ra có xác suất $P(A \cap B)$. Nếu ta biết rằng biến cố thứ hai đã xảy ra, thì biến cố thứ nhất cũng đã xảy ra với xác suất $\frac{P(A \cap B)}{P(B)}$ [@bayes1763, p. 381].

Bayes chứng minh các mệnh đề của ông bằng giá trị của các kỳ vọng, như trong một trò chơi. Andrey Kolmogorov lấy thương $\frac{P(A \cap B)}{P(B)}$ làm định nghĩa của xác suất có điều kiện, trong cuốn sách năm 1933 của ông đặt xác suất trên các tiên đề [@kolmogorov1933]. Đây là thứ tự của chương này.

## Đi tiếp đến đâu

Chương 9 hỏi khi nào tin về $B$ không thay đổi xác suất của $A$, tức là khi $P(A \mid B) = P(A)$. Các biến cố như vậy là độc lập. Chương 10 đảo ngược các xác suất có điều kiện bằng công thức Bayes, và áp dụng nó cho các xét nghiệm y khoa. Trong P1 Xác suất, xác suất có điều kiện khi biết một biến cố trở thành một độ đo xác suất mới, và kỳ vọng có điều kiện cùng xích Markov dựa trên nó.

## Các sách khác

Grinstead và Snell [@grinstead1997, Chapter 4] trình bày xác suất có điều kiện với nhiều ví dụ và mô phỏng. Blitzstein và Hwang [@blitzstein2019, Chapter 2] đặt việc lấy điều kiện vào trung tâm của xác suất, và họ thảo luận cẩn thận về bài toán hai đứa con và điều kiện bị đảo ngược. Feller [@feller1968, Chapter V] là sách kinh điển ở trình độ cao hơn. Patrick [@patrick2007] có các bài toán thi về xác suất nhiều giai đoạn.
