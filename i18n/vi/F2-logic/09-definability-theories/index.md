---
title: Tập định nghĩa được, lý thuyết và phép diễn giải
source: content/F2-logic/09-definability-theories/index.md
source_hash: "f690b8eb"
translator: agent
reviewed_by: ""
---

Chương 8 đã chỉ ra rằng các câu bậc nhất không xác định được một cấu trúc vô hạn sai khác một đẳng cấu. Chương này hỏi chúng làm được gì. Nó xét ba câu hỏi. Một công thức định nghĩa được những tập nào bên trong một cấu trúc? Khi nào một tập tiên đề quyết định được mỗi câu, để các tiên đề nói hết những gì có thể nói? Và làm sao dựng một cấu trúc bên trong một cấu trúc khác bằng các công thức, để các sự kiện về cấu trúc thứ hai trở thành các sự kiện về cấu trúc thứ nhất?

Các số hữu tỉ với thứ tự của chúng cho ví dụ đầu tiên. Hai thứ tự đếm được bất kỳ, trù mật và không có phần tử nhỏ nhất hay lớn nhất, thì đẳng cấu với nhau. Chứng minh dựng phép đẳng cấu từng cặp điểm một. Ở các bước chẵn nó lấy điểm kế tiếp bên trái và tìm một điểm tương ứng bên phải, và ở các bước lẻ nó làm điều tương tự từ bên phải. @fig:dfn-opening cho thấy các bước đầu tiên. Từ sự kiện này ta suy ra rằng các tiên đề của thứ tự trù mật không có điểm đầu mút quyết định được mỗi câu về thứ tự.

::: figure fig:dfn-opening {fig=f2-dfn-opening width=0.95}
Phép dựng tiến lùi giữa hai thứ tự trù mật đếm được $A$ và $B$. Mỗi bước thêm một cặp điểm được ghép, đánh số theo thứ tự chúng được thêm vào. Bước 1 và 3 lấy một điểm mới của $A$ và tìm một điểm của $B$ ở cùng vị trí so với các điểm đã ghép trước đó. Bước 2 và 4 đi theo chiều ngược lại. Các đường ghép không bao giờ cắt nhau, nên ánh xạ giữ thứ tự.
:::

@sec:dfn-definable định nghĩa các tập mà một công thức định nghĩa, và chỉ ra rằng một tự đẳng cấu giữ chúng cố định. @sec:dfn-theories giới thiệu lý thuyết đóng suy diễn và lý thuyết đầy đủ. @sec:dfn-categoricity chứng minh định lý Cantor bằng phương pháp tiến lùi, và tiêu chuẩn Vaught, tiêu chuẩn biến tính duy nhất của các mô hình có một cỡ thành tính đầy đủ. @sec:dfn-ef-games so sánh hai cấu trúc bằng một trò chơi, và chứng minh rằng không câu nào nói được rằng một thứ tự hữu hạn có số chẵn phần tử. @sec:dfn-quantifier-elimination khử các lượng từ khỏi mỗi công thức về một thứ tự trù mật, bằng một thuật toán. @sec:dfn-interpretations dựng các số nguyên trong các số tự nhiên và các số phức trong các số thực bằng các công thức. @sec:dfn-ax-grothendieck dùng tính compact và tính đầy đủ để chứng minh một định lý về các ánh xạ đa thức của số phức.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm các công thức định nghĩa các tập trong một cấu trúc, và dùng tự đẳng cấu để chỉ ra rằng một tập không định nghĩa được;
- quyết định một lý thuyết có đầy đủ hay không, bằng tiêu chuẩn Vaught hoặc bằng khử lượng từ;
- chứng minh định lý Cantor về các thứ tự trù mật đếm được bằng phương pháp tiến lùi;
- chơi trò chơi Ehrenfeucht-Fraïssé, và dùng nó để chỉ ra rằng một tính chất không phải là bậc nhất;
- khử lượng từ khỏi các công thức về thứ tự trù mật, bằng tay và bằng chương trình;
- đọc các phép dựng số nguyên và số hữu tỉ như các phép diễn giải;
- chứng minh định lý Ax-Grothendieck từ các sự kiện về trường hữu hạn.

## Kiến thức cần có

Bạn cần Chương 8: tương đương sơ cấp (@def:lsk-elementary-equivalence), tính compact (@thm:lsk-compactness, @cor:lsk-compactness-consequence), các trường đặc số $p$ (@prop:lsk-char-p) và các mô hình ở mỗi cỡ vô hạn (@cor:lsk-no-fixed-size). Từ Chương 5 bạn cần công thức, độ sâu lượng từ, sự thỏa mãn và đẳng cấu (@def:fol-formula, @def:fol-satisfaction, @thm:fol-isomorphism-invariance, @prop:fol-renaming). Từ Chương 2 bạn cần các dạng chuẩn (@thm:bool-normal-form). Từ F1 bạn cần [[countable-set|tập đếm được]], các số nguyên và số hữu tỉ như các lớp cặp (@def:int-pair, @def:rat-pair) và tập không đếm được $\mathcal{P}(\mathbb{N})$ (@cor:card-power-nat-uncountable).
