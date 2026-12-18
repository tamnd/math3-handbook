---
title: Luật mạnh trong trường hợp tổng quát
source: content/P3-probability-theory/04-strong-law/index.md
source_hash: "f4b65aca"
translator: agent
reviewed_by: ""
---

Với mỗi $k$, tung một đồng xu cân đối, rồi cộng thêm $+1/k$ nếu ra mặt ngửa và $-1/k$ nếu ra mặt sấp. @fig:slaw-opening vẽ hai mươi đường đi như vậy. Mỗi đường đi dường như ổn định tại một giá trị riêng của nó, và các giá trị này trải trên một khoảng có độ rộng chừng $5$. Bây giờ cộng $\pm 1/\sqrt{k}$ thay cho $\pm 1/k$. Các đường đi này không ổn định: chúng tiếp tục dịch chuyển chừng một đơn vị hoặc hơn mỗi khi $n$ tăng gấp mười. Chương trình Go của chương này cho cùng một bức tranh với mỗi hạt giống. Với hạt giống $1$, chuỗi thứ nhất bằng $2.7683$ tại $n = 10^6$, còn chuỗi thứ hai đã đi từ $5.50$ tại $n = 10^4$ đến $10.83$ tại $n = 10^6$.

::: figure fig:slaw-opening {fig=p3-slaw-opening width=1.0 panels=2}
Hai mươi đường đi của các tổng riêng của một chuỗi có các dấu ngẫu nhiên cân đối, theo $\log_{10} n$, với $n$ đến $10^5$. (a) Các số hạng $\pm 1/k$: mỗi đường đi ổn định dần. (b) Các số hạng $\pm 1/\sqrt{k}$: các đường đi tiếp tục dịch chuyển, và độ phân tán của chúng tăng như $\sqrt{\log n}$. Các dấu lấy từ bộ sinh của Python với các hạt giống từ $1$ đến $20$.
:::

Chương 3 đã chỉ ra rằng biến cố “chuỗi hội tụ” có xác suất $0$ hoặc $1$. Chương này quyết định giá trị nào là đúng, với mỗi chuỗi các số hạng độc lập. Câu trả lời là định lý ba chuỗi của Kolmogorov. Công cụ là bất đẳng thức cực đại của ông, bất đẳng thức chặn tổng riêng lớn nhất bởi phương sai của tổng riêng cuối cùng.

Một chuỗi ngẫu nhiên hội tụ cũng cho luật mạnh số lớn. Nếu $\sum_k (X_k - \mu)/k$ hội tụ thì bổ đề Kronecker, một kết quả về các dãy số thực, cho $(X_1 + \cdots + X_n)/n \to \mu$. N6 đã chứng minh luật mạnh cho các biến độc lập cùng phân phối có kỳ vọng hữu hạn bằng phương pháp của Etemadi. Ở đây cùng luật đó suy ra từ chuỗi, cùng với luật mạnh Kolmogorov cho các biến có phân phối khác nhau, và cùng với chiều đảo: khi kỳ vọng không hữu hạn, các trung bình không hội tụ. Chương này kết thúc với các ứng dụng: số lần đổi mới, hàm phân phối thực nghiệm, entropy của một nguồn và luật logarit lặp. Một gói Go tính từng ví dụ với các hạt giống cố định. Các ví dụ Go ghi một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của Python và của numpy, nên các đường đi của chúng khác các đường đi của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- tính phương sai của một chuỗi ngẫu nhiên, và dùng nó để quyết định chuỗi có hội tụ hay không;
- chứng minh bất đẳng thức cực đại Kolmogorov bằng thời điểm đầu tiên một đường đi rời khỏi một dải, và dùng bất đẳng thức Lévy cho các số hạng đối xứng;
- chứng minh rằng một chuỗi các số hạng độc lập đã quy tâm có tổng các phương sai hữu hạn thì hội tụ hầu chắc chắn;
- phát biểu và sử dụng định lý ba chuỗi, cả chiều đủ và chiều cần, cho các chuỗi có dấu và các chuỗi có đuôi nặng;
- chứng minh bổ đề Kronecker, rồi suy ra luật mạnh Kolmogorov và, bằng phép cắt cụt, luật mạnh cho một dãy độc lập cùng phân phối có kỳ vọng hữu hạn;
- chỉ ra rằng các trung bình của một dãy độc lập cùng phân phối không có kỳ vọng hữu hạn thì không hội tụ;
- áp dụng luật mạnh cho số lần đổi mới, cho hàm phân phối thực nghiệm và cho entropy của một nguồn, và phát biểu luật logarit lặp.

## Kiến thức cần có

Từ P1, bạn cần hai bổ đề Borel và Cantelli (Chương 2), bất đẳng thức Chebyshev (Chương 4), phương sai của một tổng (Chương 7) và các luật số lớn (Chương 10). Từ N6, bạn cần các định lý hội tụ (Chương 6) và luật mạnh của Etemadi (Chương 7). Từ Chương 2 và Chương 3, bạn cần công thức đuôi cho kỳ vọng, tính độc lập của các khối và luật 0-1 Kolmogorov.
