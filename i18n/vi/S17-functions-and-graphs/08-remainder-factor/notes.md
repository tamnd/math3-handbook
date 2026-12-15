---
title: "Ghi chú"
source: content/S17-functions-and-graphs/08-remainder-factor/notes.md
source_hash: "643b8b73"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mối liên hệ giữa nghiệm và nhân tử có từ trước khi nó có tên. Thomas Harriot đã biết rằng một đa thức có giá trị 0 tại $t$ thì có nhân tử $x - t$, nhưng điều này chưa được biết đến rộng rãi cho tới khi René Descartes phát biểu nó trong La Géométrie năm 1637 [@oconnor1996a].

Chặn trên của số nghiệm có lịch sử riêng của nó. Năm 1629, Albert Girard xuất bản Invention Nouvelle en l'Algèbre, một cuốn sách ngắn gồm 34 tờ. Ông là người đầu tiên khẳng định rằng một phương trình đa thức bậc $n$ luôn có $n$ nghiệm [@oconnor1996a]. Ví dụ của ông là phương trình $x^4 = 4x^3 + 7x^2 - 34x + 24$ của @exr:rft-girard, với bốn nghiệm “không hơn không kém”. Ông thấy rằng các hệ số đến từ tổng các nghiệm và tổng các tích của chúng, như trong bài tập đó [@oconnor2010]. Mục 3 chỉ chứng minh chặn trên “nhiều nhất $n$”. Để có khẳng định của Girard, ta còn phải đếm cả những nghiệm không phải là số thực. Năm 1637, Descartes viết rằng ta có thể “tưởng tượng” ra $n$ nghiệm cho mỗi phương trình bậc $n$, và những nghiệm này không ứng với một đại lượng thực nào [@oconnor1996a].

Cái tên “định lý về số dư” (remainder theorem) còn trẻ. Lần dùng đầu tiên được biết đến của nó là trong cuốn Algebra của George Chrystal, năm 1886 [@miller2026r]. Từ “nội suy” (interpolation) được John Wallis đưa vào toán học, và nó xuất hiện trong bản dịch tiếng Anh cuốn đại số của ông năm 1685 [@miller2026i].

## Kiến thức này dẫn tới đâu

Chương 9 dùng định lý về nghiệm và nhân tử để tìm các nghiệm hữu tỉ của một đa thức có hệ số nguyên: mỗi nghiệm tìm được cho một nhân tử và một thương có bậc nhỏ hơn. Chương 10 nghiên cứu những nghiệm như 1 trong $(x - 1)^2(x + 1)$, ở đó đồ thị tiếp xúc với trục $x$, và vẽ phác đồ thị của các đa thức từ các nhân tử của chúng. Chương 12 dùng các nhân tử để tìm nơi một đa thức dương hay âm. Trong S23, với số phức, chặn trên “nhiều nhất $n$ nghiệm” trở thành “đúng $n$ nghiệm” khi ta đếm chúng theo cách đúng.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] trình bày đa thức và nghiệm của chúng bằng nhiều bài toán ngắn, theo cùng thứ tự ý tưởng như chương này: trước hết là phép chia, rồi đến giá trị và nghiệm. Rusczyk và Crawford [@rusczyk2008] có các chương về đa thức với nhiều bài toán từ các kỳ thi; @exr:rft-big-remainder và @exr:rft-three-values thuộc loại bài của họ.
