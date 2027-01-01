---
title: "Đếm gần đúng và sự tương đương của nó với việc lấy mẫu"
source: content/D15-randomized-algorithms/10-counting-and-sampling/index.md
source_hash: "1b847f17"
translator: agent
reviewed_by: ""
---

Một đồ thị có bao nhiêu cặp ghép? Với một đồ thị nhỏ, chúng ta có thể liệt kê chúng. Đồ thị đầy đủ $K_4$ có $10$ cặp ghép, và một danh sách cho thấy tất cả. Một đồ thị có $100$ đỉnh có thể có khoảng $2.4 \cdot 10^{82}$ cặp ghép, và không ai có thể viết một danh sách dài như vậy. Chương này đếm gần đúng các tập như vậy từ các mẫu ngẫu nhiên của tập, với một sai số tương đối nhỏ và một xác suất cao. Chương này cũng đi theo chiều ngược lại: một bộ đếm tốt cho các mẫu tốt.

::: figure fig:cntg-k4 {fig=d15-cntg-k4 width=0.9}
$10$ cặp ghép của $K_4$, trong ba hàng theo kích thước: cặp ghép rỗng, $6$ cặp ghép có một cạnh và $3$ cặp ghép có hai cạnh. Các cạnh của mỗi cặp ghép được vẽ đậm.
:::

Công cụ chính là một tích của các tỉ số. Hãy bỏ các cạnh của một đồ thị lần lượt từng cạnh một. Ở mỗi bước, các cặp ghép không chứa cạnh bị bỏ chiếm một tỉ lệ lớn của tất cả các cặp ghép, ít nhất là một nửa. Một tỉ lệ cỡ này dễ ước lượng bằng các mẫu, và tích của các tỉ lệ là nghịch đảo của số đếm. Cùng kế hoạch đó đếm các cách tô màu bằng xích của Chương 9. Phương pháp của Karp và Luby đếm các nghiệm của một công thức ở dạng chuẩn tuyển. Với bài toán này, việc lấy mẫu đơn giản thất bại. Cuối cùng, định lý của Jerrum, Valiant và Vazirani chứng minh rằng với các bài toán tự quy dẫn, đếm gần đúng và lấy mẫu gần đều khó như nhau.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu thế nào là một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ và một bộ lấy mẫu gần đều thời gian đa thức đầy đủ, và giải thích vì sao trung vị của một vài lần chạy làm giảm xác suất thất bại;
- viết số cặp ghép của một đồ thị, hay số cách tô màu, dưới dạng một tích của các tỉ số bị chặn xa khỏi số $0$;
- chứng minh rằng một tích của các ước lượng độc lập có phương sai tương đối nhỏ, và chọn số mẫu;
- biến một bộ lấy mẫu gần đều thành một sơ đồ xấp xỉ, với tất cả các hằng số;
- chứng minh rằng sơ đồ của Karp và Luby đếm các nghiệm của một công thức ở dạng chuẩn tuyển;
- biến một sơ đồ xấp xỉ thành một bộ lấy mẫu gần đều cho một bài toán tự quy dẫn, với một bước loại bỏ để khử độ chệch;
- đếm gần đúng các cách tô màu đúng bằng $q$ màu của một đồ thị với $q > 2\Delta$, trong thời gian đa thức.

## Kiến thức cần có

Từ Chương 2, bạn cần [[median-trick|mẹo trung vị]] (@prop:bins-median-trick), và từ Chương 9, bạn cần cận của thời gian trộn của động lực học Glauber cho các cách tô màu (@thm:mcmc-colourings), cùng với ý niệm [[mixing-time|thời gian trộn]]. Từ P1, bạn cần [[variance|phương sai]], bất đẳng thức Chebyshev (@thm:chebyshev-inequality), cận hợp (@thm:union-bound) và [[total-variation-distance|khoảng cách biến phân toàn phần]] (@def:total-variation). P1 Chương 13 cho [[rejection-sampler|phép lấy mẫu loại bỏ]] (@thm:rejection-correct) và [[monte-carlo-estimator|ước lượng Monte Carlo]] đơn giản (@def:monte-carlo-estimator, @thm:monte-carlo-error). Từ D1 Chương 12 và 13, bạn cần [[matching|các cặp ghép]], [[coloring|các cách tô màu đúng]] và [[independent-set|các tập độc lập]], và D3 Chương 10 đếm [[perfect-matching|các cặp ghép hoàn hảo]] của các đồ thị phẳng (@thm:gmx-kasteleyn). D14 Chương 7 trình bày lớp #P và các sơ đồ xấp xỉ bằng ngôn ngữ của độ phức tạp, nhưng bạn không cần chương đó: chúng tôi định nghĩa lại những gì chúng tôi dùng. Từ Chương 1, bạn cần các thuật toán [[las-vegas-algorithm|Las Vegas]] và [[monte-carlo-algorithm|Monte Carlo]]. @sec:cntg-karp-luby nhắc lại dạng chuẩn tuyển của một công thức Boole.
