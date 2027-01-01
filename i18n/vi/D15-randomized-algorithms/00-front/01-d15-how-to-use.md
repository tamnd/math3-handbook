---
title: "Cách dùng cuốn sách này"
source: content/D15-randomized-algorithms/00-front/01-d15-how-to-use.md
source_hash: "733ec996"
translator: agent
reviewed_by: ""
---

Lấy hai bản sao của đồ thị đầy đủ $K_4$ và nối chúng bằng một cạnh. Đồ thị này có 8 đỉnh và 13 cạnh, và cạnh duy nhất giữa hai bản sao là mắt xích yếu của nó: nếu cạnh này đứt, đồ thị tách thành hai phần. Một chương trình không nhìn thấy hình vẽ. Nó chỉ thấy một danh sách gồm 13 cặp. Làm sao nó tìm được mắt xích yếu?

Đây là một quy tắc dùng đồng xu. Chọn ngẫu nhiên một cạnh và gộp hai đầu của nó thành một đỉnh. Giữ lại các cạnh mà bây giờ cùng nối một cặp đỉnh, và bỏ các cạnh đã trở thành khuyên. Lặp lại việc này cho đến khi còn hai đỉnh, rồi trả về các cạnh giữa chúng. Quy tắc không bao giờ nhìn vào hình dạng của đồ thị. Thế mà một lần chạy trả về mắt xích yếu với xác suất $\frac{6571}{15015} \approx 0.4376$. Mười lần chạy độc lập đều bỏ lỡ nó với xác suất khoảng $0.0032$, và chương trình giữ kết quả nhỏ nhất trong các lần chạy. Chương 1 chứng minh rằng quy tắc này dùng được cho mọi đồ thị: trên một đồ thị có $n$ đỉnh, một lần chạy tìm được một lát cắt nhỏ nhất với xác suất ít nhất là $2/(n(n-1))$.

Ý tưởng của cuốn sách này nằm trong ví dụ trên. Đầu vào không thể đánh lừa một đồng xu. Một đối thủ biết trước một quy tắc cố định có thể chọn một đầu vào xấu cho nó, nhưng không làm được thế với một quy tắc được chọn ngẫu nhiên sau khi có đầu vào. Vì vậy việc phân tích một thuật toán ngẫu nhiên hóa đặt ra hai câu hỏi: xác suất của một sai sót là bao nhiêu, và trung bình thuật toán chạy bao lâu. Các câu trả lời đến từ một số ít công cụ của các cuốn sách trước: tính tuyến tính của kỳ vọng, các bất đẳng thức Markov và Chebyshev, các cận Chernoff và Hoeffding, cận hợp, martingale và xích Markov.

Trước hết cuốn sách dùng các công cụ này để xây dựng các thuật toán nhanh. Sau đó nó dùng chúng để đếm. Vĩnh thức của một ma trận vuông $A = (a_{ij})$ là tổng của các tích $a_{1\sigma(1)} a_{2\sigma(2)} \cdots a_{n\sigma(n)}$ trên mọi hoán vị $\sigma$. Nó là định thức mà không có các dấu. Với một ma trận gồm các số không và số một, vĩnh thức đếm các cặp ghép hoàn hảo của một đồ thị hai phía, và với ma trận 3 nhân 3 gồm toàn số một thì nó bằng $3! = 6$. Phép khử Gauss tính một định thức bằng $O(n^3)$ phép toán, nhưng nó cần các dấu. Năm 1979, Valiant chứng minh rằng việc tính chính xác vĩnh thức của một ma trận gồm các số không và số một là #P-đầy đủ. Vậy một thuật toán đa thức cho việc này sẽ đếm được các nghiệm của mỗi bài toán trong NP trong thời gian đa thức. Cột mốc của cuốn sách này là định lý của Jerrum, Sinclair và Vigoda năm 2004. Lấy một ma trận có các phần tử không âm và một số $\varepsilon > 0$. Khi đó một thuật toán ngẫu nhiên hóa tìm được vĩnh thức sai khác không quá một thừa số $1 \pm \varepsilon$ với xác suất ít nhất là $\frac34$, và thời gian của nó là đa thức theo $n$ và $1/\varepsilon$.

Chứng minh dùng các phần của các Chương 1, 2, 9, 10 và 11, và toàn bộ Chương 12. Nó dựng một xích Markov trên các cặp ghép của một đồ thị, chứng minh rằng xích trộn nhanh, và biến các mẫu của xích thành một số đếm. @fig:d15-chapter-graph cho thấy mười hai chương và cách chúng phụ thuộc vào nhau.

::: figure fig:d15-chapter-graph {fig=d15-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn. Các khung của cùng một phần có chung một màu, và khung viền dày đánh dấu Chương 12, chương có cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng một chương mà từ đó có một đường đi theo các mũi tên tới nó, và hình không vẽ mũi tên cho cách dùng như vậy. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Đồng xu làm cho nhiều thuật toán đơn giản và nhanh. Một phần tử chốt ngẫu nhiên làm cho sắp xếp nhanh chạy nhanh trên mọi đầu vào, và một hàm băm ngẫu nhiên rải mọi tập khóa lên một bảng. Một bước ngẫu nhiên khám phá một đồ thị với ít bộ nhớ. Một bản phác thảo ngẫu nhiên của một luồng dữ liệu dài trả lời các câu hỏi về luồng chỉ với vài từ bộ nhớ. Với việc đếm, đồng xu còn làm được nhiều hơn: một mẫu ngẫu nhiên của một tập lớn các đối tượng cho biết tập đó lớn đến mức nào.

Khi học xong cuốn sách, bạn có thể:

- tìm một lát cắt nhỏ nhất bằng phép co cạnh, chặn số lát cắt nhỏ nhất, và biến một thuật toán Monte Carlo thành một thuật toán có sai số nhỏ hơn;
- chứng minh các cận Chernoff dạng nhân và dùng chúng cho mô hình bỏ bi vào hộp, với một và với hai lựa chọn;
- dựng một bảng băm hoàn hảo trong thời gian kỳ vọng tuyến tính, phân tích băm chim cu và chọn các tham số của một bộ lọc Bloom;
- kiểm tra sự bằng nhau của các xâu, của các tích ma trận và của các đa thức với ít bit ngẫu nhiên, và tìm song song một cặp ghép hoàn hảo nhờ bổ đề cô lập;
- tính thời gian chạm, thời gian khứ hồi và thời gian phủ của các bước ngẫu nhiên từ điện trở hiệu dụng, và lấy mẫu một cây khung đều;
- ước lượng mômen bậc hai, các phần tử xuất hiện nhiều và số phần tử phân biệt của một luồng dữ liệu với ít bộ nhớ;
- giảm số chiều của một tập điểm và tìm các láng giềng gần bằng phép băm;
- chạy thuật toán lấy mẫu lại và phân tích nó bằng nén entropy, và lấy mẫu chính xác bằng cách loại bỏ từng phần;
- chặn thời gian trộn của động lực học Glauber bằng ghép cặp theo đường, và lấy mẫu chính xác bằng ghép cặp từ quá khứ;
- chuyển qua lại giữa việc đếm xấp xỉ và việc lấy mẫu gần đều cho các bài toán tự quy dẫn;
- chặn khe phổ của một xích bằng các đường chính tắc, và đếm xấp xỉ các cặp ghép của một đồ thị;
- theo dõi chứng minh rằng vĩnh thức của một ma trận không âm có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất hoặc năm thứ hai cao học đã học xong D4 Phương pháp xác suất, D12 Thuật toán và P4 Quá trình ngẫu nhiên. Sinh viên khoa học máy tính, sinh viên tổ hợp và sinh viên xác suất đều dùng được. Người lớn học ở nhà cũng dùng được sách, vì mỗi bài tập đều có lời giải. D20 Mở rộng tuyến tính và số chiều của tập sắp thứ tự và D26 Độ phức tạp chi tiết bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ D12: máy RAM theo từ và chi phí kỳ vọng ở Chương 1, sắp xếp nhanh ngẫu nhiên hóa và phép chọn ngẫu nhiên hóa ở các Mục 2.3 và 2.6. Các Mục 4.6 và 4.7 có phép băm với nối chuỗi và địa chỉ mở, và Mục 10.2 có các dấu vân tay của Rabin và Karp. Chương 9 có định lý luồng cực đại lát cắt cực tiểu.
- Từ D4: nguyên lý mômen bậc nhất ở Mục 1.2, và bổ đề địa phương cùng thuật toán của Moser và Tardos ở Chương 5. Chương 7 có martingale phơi bày, và Chương 11 có phương pháp kỳ vọng có điều kiện và các không gian mẫu nhỏ.
- Từ P4: thời gian trộn, phép ghép cặp, thời điểm đạt phân phối dừng mạnh, khe phổ và độ dẫn ở Chương 4, và các hàm điều hòa của một xích ở Mục 3.2. Chương 2 có các độ đo bất biến và các thời gian quay lại của một xích.
- Từ P1: kỳ vọng và các bất đẳng thức Markov và Chebyshev ở Chương 4, và các cận Chernoff và Hoeffding ở Mục 10.3. Chương 12 có các xích Markov và các phân phối dừng của chúng, và Mục 13.7 có quy tắc Metropolis. Từ P3: martingale, thời điểm dừng, định lý dừng tùy chọn, các đẳng thức Wald và bất đẳng thức Azuma ở Chương 10.
- Từ D3: định lý ma trận-cây ở Mục 10.2 và ma trận Tutte ở Mục 10.4. Từ D1: cặp ghép và định lý Hall ở Chương 12. Từ A1: định thức ở Chương 7.

Bạn không cần lý thuyết độ phức tạp. Một số mục nêu tên các lớp của D14 Độ phức tạp tính toán, nhưng mỗi từ mà văn bản dùng đều được định nghĩa lại ở đây trong một câu, và không chứng minh nào dùng một lớp. Nếu một chứng minh dùng thêm một kết quả từ một cuốn sách trước, văn bản nêu chỗ của nó. Hãy làm bài kiểm tra @sec:d15-are-you-ready trước. Bài này mất khoảng 75 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các số nhỏ, chẳng hạn một đồ thị có 8 đỉnh hay một luồng dữ liệu gồm 20 chữ cái. Bạn kiểm tra được các dữ kiện bằng tay hoặc bằng vài dòng chương trình. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Các mục. Mỗi thuật toán được chạy bằng tay trước trên một đầu vào nhỏ. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong bốn dòng.
4. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
5. Các chương trình. Chúng được viết bằng ngôn ngữ Go, trong thư mục `examples/D15` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các con số trong văn bản. Ở đâu tìm được một xác suất chính xác, chương trình tìm nó bằng các phân số chính xác. Một con số từ một mô phỏng được cho cùng với hạt giống, số lần chạy và một khoảng của nó.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các đồ thị đơn và các phân phối xác suất trên các tập đếm được, nhưng phần lớn các định lý của cuốn sách này về thuật toán vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, từ Mục 1.6 trở đi.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Từ 15 đến 18 bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) đánh dấu một bài toán dài hơn, đi từng bước tới một định lý nằm ngoài văn bản. Mỗi bài tập đều có lời giải.

## Ba loại phát biểu

Lĩnh vực này tiến nhanh, và một số định lý của nó có chứng minh dài. Vì vậy cuốn sách xếp các phát biểu của nó thành ba loại.

- Phần lớn các định lý có chứng minh đầy đủ ở đây, hoặc trong một cuốn sách trước mà văn bản nêu tên.
- Một số định lý được phát biểu mà không chứng minh. Văn bản đánh dấu chúng bằng các từ “chỉ phát biểu” và nêu nguồn, và ngay tại chỗ đó nó nói rằng chứng minh không được đưa ra ở đây. Không định lý nào có chứng minh đầy đủ lại dựa vào một định lý chỉ phát biểu.
- Một số câu hỏi còn mở. Các từ “còn mở” luôn đi kèm một ngày tháng. Một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng của nó, và không chứng minh nào dùng nó.

## Cách đọc

Hãy chạy mỗi thuật toán bằng tay trước khi đọc chứng minh của nó. Một số ít đầu vào trở lại trong nhiều chương.

- Đồ thị đầy đủ $K_4$, chu trình $C_6$, và hai bản sao của $K_4$ được nối bằng một cạnh.
- Đường đi và chu trình trên $n$ đỉnh, và đồ thị kẹo mút: một đồ thị đầy đủ có một đường đi gắn vào một trong các đỉnh của nó.
- Hình siêu lập phương $\{0, 1\}^d$.
- Ma trận 3 nhân 3 gồm toàn số một, đồ thị hai phía đầy đủ $K_{3,3}$, và chu trình $C_8$ xem như một đồ thị hai phía.
- Một luồng dữ liệu gồm 20 phần tử trên các chữ cái từ a đến e.

Ba thói quen sẽ có ích. Thứ nhất, với mỗi thuật toán, hãy nói nó là một thuật toán Las Vegas hay một thuật toán Monte Carlo trước khi bạn đọc chứng minh. Mỗi thuật toán của cuốn sách đều nói nó thuộc loại nào. Thứ hai, hãy hỏi xem chứng minh dùng tính độc lập ở đâu. Một lỗi hay gặp là dùng cùng những đồng xu hai lần. Thứ ba, hãy thay các con số vào mỗi cận. Một cận như $2/(n(n-1))$ hay $e^{-\mu \delta^2/3}$ nói được nhiều hơn hẳn khi bạn thấy nó với $n = 100$ hay $\mu = 50$.

## Ký hiệu

Mô hình tính toán là máy RAM theo từ của D12 với thêm một phép toán. Trong một đơn vị thời gian, máy có thể tung một đồng xu cân đối, hoặc rút một số đều từ $\{1, \dots, k\}$ với một $k$ cho trước. Mục 1.2 nói điều này một lần, và mỗi chương nhắc lại nó trong một câu. “Với xác suất cao” nghĩa là với xác suất ít nhất là $1 - 1/n$, trong đó $n$ là kích thước của đầu vào, trừ khi câu văn nêu một cận khác. Mỗi định lý phát biểu đầy đủ cận của nó.

Một thuật toán Las Vegas luôn đúng, và thời gian chạy của nó là ngẫu nhiên. Một thuật toán Monte Carlo có thời gian chạy bị chặn, và nó có thể sai. Chương 1 định nghĩa cẩn thận cả hai từ này.

Các chữ $\mathbb{P}$, $\mathbb{E}$ và $\operatorname{Var}$ là xác suất, kỳ vọng và phương sai, như trong P1. Trong một đồ thị, $n$ là số đỉnh và $m$ là số cạnh. Trong Chương 2, $m$ viên bi được bỏ vào $n$ hộp, và mỗi phát biểu ở đó nêu lại $m$ và $n$ của nó. Một ước lượng $(\varepsilon, \delta)$ sai khác giá trị thật không quá một thừa số $1 \pm \varepsilon$ với xác suất ít nhất là $1 - \delta$. Chữ $\mu$ là trung bình của một tổng trong một cận Chernoff, và $H_n = 1 + \frac12 + \dots + \frac1n$ là số điều hòa.

Với một xích Markov, $P$ là ma trận chuyển và $\pi$ là phân phối dừng, như trong P4. Thời gian chạm từ $u$ đến $v$ là $H(u, v)$, thời gian khứ hồi là $C(u, v)$, và điện trở hiệu dụng là $R(u, v)$. Thời gian trộn là $t_{\mathrm{mix}}(\varepsilon)$, thời gian hồi phục là $t_{\mathrm{rel}}$, và $\gamma$ là khe phổ của xích lười. Độ dẫn là $\Phi$, mà P4 viết là $\Phi_*$, và $\mathcal{E}(f, f)$ là dạng Dirichlet. Một đường chính tắc từ $x$ đến $y$ là $\gamma_{xy}$, và $\rho$ là độ tắc nghẽn. Vĩnh thức là $\operatorname{per}(A)$, và $\mathcal{M}$ là tập các cặp ghép hoàn hảo.

Lôgarit $\ln$ là lôgarit tự nhiên, còn $\log_2$ là lôgarit cơ số 2. Văn bản chỉ viết $\log$ không có cơ số ở bên trong $O(\cdot)$, nơi cơ số không quan trọng. Một chỉ dẫn như “D12, Mục 9.4” trỏ tới một mục của D12.

## Bốn phần

Phần I, các Chương 1 đến 4, có các cách thiết kế cơ bản. Chương 1 định nghĩa hai loại thuật toán ngẫu nhiên hóa và tìm một lát cắt nhỏ nhất bằng phép co cạnh. Chương 2 bỏ bi vào hộp, chứng minh các cận Chernoff mà phần còn lại của cuốn sách dùng, và chỉ ra rằng hai lựa chọn ngẫu nhiên tốt hơn một lựa chọn rất nhiều. Chương 3 dựng các bảng băm: băm phổ quát, băm hoàn hảo, băm chim cu và các bộ lọc Bloom. Chương 4 kiểm tra xem hai đối tượng có bằng nhau không bằng một dấu vân tay ngẫu nhiên ngắn, và tìm các cặp ghép hoàn hảo bằng đa thức.

Phần II, các Chương 5 đến 7, có các bước ngẫu nhiên và dữ liệu. Chương 5 tính thời gian chạm và thời gian phủ của các bước ngẫu nhiên từ một mạng điện, và lấy mẫu một cây khung đều. Chương 6 đọc một luồng dữ liệu dài một lần và giữ một bản phác thảo nhỏ của nó. Chương 7 đưa các điểm vào một không gian ít chiều và tìm các láng giềng gần.

Phần III, các Chương 8 và 9, lấy mẫu. Chương 8 phân tích thuật toán lấy mẫu lại của bổ đề địa phương bằng nén entropy, và lấy mẫu chính xác bằng cách loại bỏ từng phần. Chương 9 dựng các xích Markov cho các phép tô màu và cho các mô hình của vật lý, chặn thời gian trộn của chúng bằng ghép cặp theo đường, và lấy mẫu chính xác bằng ghép cặp từ quá khứ.

Phần IV, các Chương 10 đến 12, đếm. Chương 10 chỉ ra rằng đếm xấp xỉ và lấy mẫu gần đều là cùng một bài toán với nhiều họ đối tượng. Chương 11 chặn thời gian trộn của một xích bằng các đường chính tắc và đếm các cặp ghép của một đồ thị. Chương 12 chứng minh cột mốc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các chứng minh trong các mục của nó dùng đến, và chương trình của @fig:d15-chapter-graph kiểm tra điều này theo từng mục. Các lộ trình bỏ qua mục đầu tiên của mỗi chương, mục có câu hỏi mở đầu. Bạn cũng nên đọc mục đó: nó không cần gì trước, và nó nói vì sao có chương ấy.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.2, 1.3, 2.2, 2.3, 9.2 và 10.2 đến 10.4. Tiếp theo là Mục 11.2 đến 11.4, 11.6 và 12.2 đến 12.7.
- Phép băm và dữ liệu: các Chương 1 đến 3, rồi các Chương 6 và 7.
- Bước ngẫu nhiên và bổ đề địa phương: Mục 1.2 và 1.3, rồi các Chương 5 và 8.
- Lấy mẫu và đếm: Mục 1.2, 1.3, 2.2 và 2.3, rồi các Chương 9 đến 12.
- Một khóa học một học kỳ: Mục 1.2 đến 1.5, 2.2 đến 2.4, 2.6, 2.7, 3.2, 3.3, 3.6, 4.2 đến 4.4 và 4.6. Tiếp theo là Mục 5.2 đến 5.5, 6.2 đến 6.4, 7.2, 7.5, 9.2 đến 9.4, 9.7 và 10.2 đến 10.5.
