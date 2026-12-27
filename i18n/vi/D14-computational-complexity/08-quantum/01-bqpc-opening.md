---
title: "Các đường đi triệt tiêu nhau"
source: content/D14-computational-complexity/08-quantum/01-bqpc-opening.md
source_hash: "5ccc05b8"
translator: agent
reviewed_by: ""
---

## Đồng xu cân đối

Một máy có một bit tung một đồng xu cân đối và ghi kết quả đè lên bit đó. Từ $0$ máy đi tới $0$ hoặc tới $1$, mỗi khả năng với xác suất $\frac12$, và từ $1$ cũng vậy. Sau hai bước có bốn đường đi từ $0$. Hai đường đi kết thúc ở $0$ và hai đường đi kết thúc ở $1$. Xác suất của một đường đi là tích của hai số trên đường đi đó, tức là $\frac14$. Xác suất của một điểm cuối là tổng theo các đường đi tới điểm cuối đó. Vậy cả hai điểm cuối đều có xác suất $\frac12$, như phần bên trái của @fig:bqpc-paths cho thấy.

Xác suất không bao giờ âm. Nếu một đường đi tới một điểm cuối có xác suất dương, thì không đường đi nào khác lấy đi được xác suất đó.

## Đồng xu lượng tử

Bây giờ ta đổi hai quy tắc.

1. Một bước có một *biên độ*, là một số thực có thể âm. Biên độ của một đường đi là tích các biên độ trên đường đi đó, và biên độ của một điểm cuối là tổng theo tất cả các đường đi tới điểm cuối đó.
2. Nếu ta nhìn vào điểm cuối, ta thấy nó với xác suất bằng *bình phương* biên độ của nó.

Đồng xu lượng tử có biên độ $\frac{1}{\sqrt2}$ cho các bước $0 \to 0$, $0 \to 1$ và $1 \to 0$, và biên độ $-\frac{1}{\sqrt2}$ cho bước $1 \to 1$. Sau một bước từ $0$, cả hai điểm cuối đều có biên độ $\frac{1}{\sqrt2}$, do đó có xác suất $\frac12$. Sau một bước từ $1$, các biên độ là $\frac{1}{\sqrt2}$ và $-\frac{1}{\sqrt2}$, với cùng các xác suất đó. Nếu ta nhìn sau mỗi bước, đồng xu này là một đồng xu cân đối.

::: example ex:bqpc-two-steps (Hai bước của đồng xu lượng tử)
Bắt đầu từ $0$ và đi hai bước mà không nhìn. Bốn đường đi có các biên độ
$$ 0 \to 0 \to 0 : \tfrac12 , \qquad 0 \to 1 \to 0 : \tfrac12 , \qquad 0 \to 0 \to 1 : \tfrac12 , \qquad 0 \to 1 \to 1 : -\tfrac12 . $$
Điểm cuối $0$ có biên độ $\frac12 + \frac12 = 1$. Điểm cuối $1$ có biên độ $\frac12 - \frac12 = 0$. Vậy ta thấy $0$ với xác suất $1$. Hai đường đi tới $1$ có dấu ngược nhau, và chúng triệt tiêu nhau.

Nếu ta nhìn sau bước thứ nhất, ta thấy $0$ hoặc $1$ với xác suất $\frac12$. Khi đó bước thứ hai bắt đầu từ một bit đã biết, và chỉ có một đường đi dẫn tới mỗi điểm cuối. Lúc này ta thấy $1$ ở cuối với xác suất $\frac12$.
:::

Vậy một lần nhìn ở giữa làm thay đổi kết quả. Nói rằng sau bước thứ nhất bit là $0$ hoặc $1$ và ta không biết là số nào thì chưa đủ. Cả hai đường đi đều tham gia vào tổng.

## Chương này làm gì với điều đó

Một máy có đồng xu chấp nhận với xác suất bằng số đường đi chấp nhận của nó chia cho số tất cả các đường đi. Một máy lượng tử có thể chọn các dấu sao cho các đường đi tới các câu trả lời sai triệt tiêu nhau. Điều này chỉ xảy ra được nếu các đường đi gặp nhau: chúng phải kết thúc ở cùng một từ. Mọi thuật toán trong chương này đều sắp xếp những cuộc gặp như vậy.

Lợi ích lớn đến mức nào? Các tổng có số số hạng lớn theo hàm mũ, nhưng một máy dùng không gian đa thức cộng được chúng.

::: check chk:bqpc-opening
1. Đi hai bước của đồng xu lượng tử, bắt đầu từ $1$. Biên độ của hai điểm cuối là bao nhiêu?
2. Đi ba bước của đồng xu lượng tử, bắt đầu từ $0$. Có bao nhiêu đường đi, và xác suất của mỗi điểm cuối là bao nhiêu?
3. Một đồng xu có biên độ $\frac{1}{\sqrt2}$ cho cả bốn bước. Các biên độ sau hai bước từ $0$ là bao nhiêu? Vì sao đồng xu này không hợp lý?
:::
