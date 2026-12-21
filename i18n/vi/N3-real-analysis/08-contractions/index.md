---
title: Nguyên lý ánh xạ co và các ứng dụng
source: content/N3-real-analysis/08-contractions/index.md
source_hash: "60a9647f"
translator: agent
reviewed_by: ""
---

Nhiều phương trình của giải tích có dạng $x = f(x)$, trong đó ẩn $x$ là một số, một vectơ, một hàm hay một tập. Một nghiệm là một điểm bất động của $f$. Nếu $f$ kéo các điểm lại gần nhau theo một hệ số cố định, một phương pháp đơn giản sẽ tìm ra nghiệm: bắt đầu từ một điểm bất kỳ và áp dụng $f$ hết lần này đến lần khác. Trong @fig:cmap-opening, các bước lặp của hàm côsin trên $[0, 1]$ đi vòng theo một đường xoắn ốc, và chúng hội tụ về điểm duy nhất mà đồ thị cắt đường chéo.

::: figure fig:cmap-opening {fig=n3-cmap-opening width=0.6}
Các bước lặp $x_{n+1} = \cos x_n$ từ $x_0 = 0$. Một bước thẳng đứng đi từ $x_n$ tới đồ thị, và một bước nằm ngang quay về đường chéo, tại điểm $x_{n+1}$. Các bước co lại theo một hệ số nhiều nhất là $\sin 1 \approx 0.84$, và đường xoắn ốc khép lại tại điểm bất động $p \approx 0.739$.
:::

N1 đã chứng minh phương pháp này trên một đoạn đóng. Chứng minh chỉ dùng khoảng cách và tính đầy đủ của đường thẳng, nên nó đúng trong mọi không gian mêtric đầy đủ. Đây là nguyên lý ánh xạ co của Banach. Chương này chứng minh nguyên lý đó với hai cận cho sai số, rồi áp dụng nó trong các không gian đầy đủ của những chương trước.

Trong một không gian Banach các toán tử, nguyên lý cho ta chuỗi Neumann, chuỗi này nghịch đảo $I - T$ khi $T$ nhỏ, và trong $\mathbb{R}^n$ nó cho phép lặp Jacobi để giải các hệ tuyến tính. Trong $C[a, b]$, nó giải các phương trình tích phân, và qua đó giải bài toán giá trị ban đầu $y' = f(t, y)$, $y(a) = y_0$. Một chuẩn có trọng làm cho toán tử tích phân thành một ánh xạ co trên toàn bộ đoạn, nên nghiệm tồn tại ở mọi nơi mà $f$ là một hàm Lipschitz theo $y$. Cũng các cận đó cho thấy nghiệm phụ thuộc liên tục vào dữ liệu.

Ứng dụng cuối cùng là cho các tập. Các tập compact không rỗng của một không gian đầy đủ tạo thành một không gian đầy đủ, với khoảng cách Hausdorff. Một họ hữu hạn các ánh xạ co tác động lên không gian này như một ánh xạ co duy nhất, và điểm bất động của nó là một fractal như tập Cantor, tam giác Sierpiński hay một cây dương xỉ. Chương kết thúc với các điểm bất động đến từ tính compact và tính liên thông, chứ không đến từ một ánh xạ co.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra rằng một ánh xạ là ánh xạ co, và tìm điểm bất động của nó bằng phép lặp với một cận tiên nghiệm hoặc một cận hậu nghiệm cho sai số;
- nghịch đảo $I - T$ bằng chuỗi Neumann, và giải một hệ tuyến tính chéo trội bằng phép lặp Jacobi;
- giải các phương trình tích phân Fredholm và Volterra bằng phép lặp;
- chứng minh định lý Picard-Lindelöf trên toàn bộ một đoạn với một chuẩn có trọng, và chặn ảnh hưởng của một thay đổi trong dữ liệu;
- tính khoảng cách Hausdorff, và tìm tập hút của một hệ hàm lặp;
- vẽ một tập hút bằng một chương trình, bằng trò chơi hỗn loạn và bằng phép lặp trên các tập.

## Kiến thức cần có

Từ Chương 3, bạn cần các không gian đầy đủ và các bước theo cấp số nhân của một dãy Cauchy (@def:cmpl-complete, @prop:cmpl-geometric-steps, @thm:cmpl-closed-subspace). Từ Chương 4 và 5, bạn cần các tập compact, tính hoàn toàn bị chặn và các ánh xạ Lipschitz (@def:cpt-compact, @cor:cpt-closed-totally-bounded, @thm:mcont-compact-image, @def:mcont-lipschitz). Từ Chương 7, bạn cần các không gian Banach, không gian $L(V)$ và các toán tử tích phân (@def:nsp-banach-space, @thm:nsp-ck-banach, @thm:nsp-absolute-series, @thm:nsp-bounded-continuous, @sec:nsp-operators). Từ N1, bạn cần các điểm bất động trên một đoạn, công thức hình thang, và bài toán giá trị ban đầu cùng bất đẳng thức Grönwall (@thm:contraction-fixed-point, @thm:trapezoidal-error, @thm:picard-lindelof, @thm:gronwall).
