---
title: Độ lệch lớn và định lý Cramér
source: content/P3-probability-theory/08-large-deviations/index.md
source_hash: "827b452b"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối $1000$ lần. Số lần ra mặt ngửa gần $500$, và định lý giới hạn trung tâm cho biết gần đến mức nào: với xác suất khoảng $0.95$, nó nằm trong khoảng $\pm 31$ quanh $500$. Xác suất có $800$ lần ngửa trở lên là bao nhiêu? Đáp số chính xác là $8.2 \times 10^{-86}$. Xấp xỉ chuẩn cho $1.4 \times 10^{-80}$, lớn gấp $170\,000$ lần. Với $600$ lần ngửa trở lên, hai con số khớp nhau tốt, nhưng với $800$, định lý giới hạn trung tâm sai đến năm bậc độ lớn. @fig:ldev-opening cho thấy hai đuôi với $n = 25, 50, \ldots, 1000$.

::: figure fig:ldev-opening {fig=p3-ldev-opening width=1.0 panels=2}
Đuôi $p_n = \mathbb{P}(S_n \ge xn)$ của một đồng xu cân đối, với $x = 0.6$ và $x = 0.8$. (a) $\log_{10} p_n$ theo $n$: đuôi chính xác (chấm), xấp xỉ chuẩn (nét đứt) và cận Chernoff $e^{-n I(x)}$ (nét liền), với $I$ lấy từ @eq:ldev-coin-rate. (b) Số mũ $-\frac1n \log p_n$ (chấm), số mũ này tiến tới $I(x)$ (đường liền). Xấp xỉ chuẩn có số mũ giới hạn là $2(x - \frac12)^2$ (đường nét đứt), quá nhỏ với $x = 0.8$.
:::

Chương này nói về những biến cố hiếm như vậy: các độ lệch cỡ $n$ của một tổng gồm $n$ số hạng độc lập, không phải cỡ $\sqrt{n}$. Xác suất của chúng giảm theo hàm mũ của $n$, và số mũ là một hàm $I$ đến từ hàm sinh mômen qua một biến đổi Legendre. Định lý Cramér nói rằng $\mathbb{P}(S_n \ge nx) = e^{-n I(x) + o(n)}$. Cận trên là cận Chernoff của P1. Cận dưới đến từ một phép đổi xác suất: nghiêng phân phối sao cho giá trị hiếm trở thành giá trị điển hình, rồi trả giá cho phép nghiêng bằng mật độ của nó.

Cùng các ý tưởng đó áp dụng được cho tần suất thực nghiệm của một con xúc xắc, khi đó số mũ là entropy tương đối và phép chứng minh đếm các dãy có tần suất cho trước. Ta kết thúc với ba ứng dụng: mô phỏng các biến cố hiếm, sự phá sản của một công ty bảo hiểm, và sai số của một kiểm định thống kê.

Các ví dụ Go tính các đuôi chính xác của các tổng nhị thức và tổng xúc xắc, các hàm tốc độ, cùng các ước lượng thông thường và ước lượng nghiêng cho các xác suất hiếm. Chúng nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- tính đuôi chính xác của một tổng nhị thức và giải thích vì sao định lý giới hạn trung tâm thất bại ở xa kỳ vọng;
- tính hàm sinh tích lũy $\Lambda$ và biến đổi Legendre $I$ của nó cho các phân phối thông dụng, và chứng minh các tính chất của $I$;
- chứng minh cận trên Cramér với mọi $n$, và dùng nó cho các tập đóng;
- nghiêng mũ một phân phối, và tìm phân phối nghiêng có kỳ vọng bằng một giá trị cho trước;
- chứng minh định lý Cramér, với cận dưới thu được bằng phép nghiêng;
- đếm các kiểu của một bảng chữ cái hữu hạn, và chứng minh định lý Sanov bằng phương pháp kiểu;
- thu được hàm tốc độ Cramér như một entropy tương đối nhỏ nhất;
- ước lượng một xác suất hiếm bằng lấy mẫu theo trọng số, và chặn xác suất phá sản của một công ty bảo hiểm.

## Kiến thức cần có

Từ P1, bạn cần bất đẳng thức Markov, bất đẳng thức Jensen, hàm sinh mômen và cận Chernoff (Chương 4, 9 và 10). Từ N6, bạn cần bất đẳng thức Hölder (Chương 8). Từ N1, bạn cần các hàm lồi và công thức Stirling. Từ Chương 2, bạn cần các phép đổi xác suất và phép nghiêng mũ của @eq:pexp-tilt, và từ Chương 6 là định lý giới hạn trung tâm.
