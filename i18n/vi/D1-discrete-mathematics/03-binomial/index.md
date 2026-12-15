---
title: Hệ số nhị thức
source: content/D1-discrete-mathematics/03-binomial/index.md
source_hash: "e32a697c"
translator: agent
reviewed_by: ""
---

Hàng 4 của tam giác Pascal là 1, 4, 6, 4, 1. F1 Chương 7 đã dựng nó bằng quy tắc Pascal: mỗi số bằng tổng của hai số ngay phía trên. Chương 2 gặp lại các số này dưới dạng số đếm: có 6 cách chọn 2 người trong 4 người. Cộng các số của hàng 4, bạn được 16, số tất cả các tập con của một tập bốn phần tử. Cộng chúng với dấu đan xen, $1 - 4 + 6 - 4 + 1$, bạn được 0. Mỗi sự kiện như thế là một đẳng thức, và mỗi đẳng thức đều có lý do của nó. Chương này đưa ra các lý do đó.

::: figure fig:subset-layers {fig=d1-subset-chain width=0.8}
Tám tập con của $\{1, 2, 3\}$ là các đỉnh của một hình lập phương, nhìn dọc theo đường chéo chính và xếp theo số phần tử từ dưới lên trên. Một cạnh nối hai tập con sai khác nhau đúng một phần tử. Các tầng chứa $1, 3, 3, 1$ tập con, đó là hàng 3 của tam giác Pascal. Bốn tập con không chứa 3 tạo thành mặt màu xám, bốn tập con chứa 3 tạo thành mặt có màu, và các cạnh nét đứt là các cạnh thêm phần tử 3.
:::

Một hệ số nhị thức có hai nghĩa, một quy tắc và một số đếm, và Mục 1 chứng minh rằng hai nghĩa này trùng nhau; @fig:subset-layers minh họa ý tưởng đó trên một hình lập phương. Sau đó chương chứng minh các đẳng thức theo hai cách. Một chứng minh bằng phép đếm tìm một tập mà cả hai vế cùng đếm. Một chứng minh bằng đại số khai triển một lũy thừa của $1 + x$ rồi so sánh các hệ số. Phần giữa của mỗi hàng được chú ý đặc biệt: hệ số trung tâm $\binom{2n}{n}$ là số lớn nhất của hàng, và ta chặn nó bằng các lũy thừa của 4. Các đường đi trên lưới buộc phải nằm dưới một đường thẳng dẫn tới nguyên lý phản xạ và bài toán lá phiếu, một câu hỏi về một cuộc bầu cử. Chương kết thúc với tam giác theo môđun một số nguyên tố, ở đó các khối $2^k$ hàng tạo nên một hình mẫu gồm các tam giác lồng trong các tam giác.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng quy tắc Pascal và phép đếm các tập con $k$ phần tử xác định cùng những số $\binom{n}{k}$;
- chứng minh các đẳng thức nhị thức bằng cách đếm một tập theo hai cách, trong đó có tính đối xứng, đẳng thức gậy khúc côn cầu và đẳng thức Vandermonde;
- chứng minh các đẳng thức bằng định lý nhị thức, bằng cách thay các giá trị cho $x$ hoặc lấy đạo hàm;
- chặn hệ số nhị thức trung tâm $\binom{2n}{n}$ giữa $4^n/(2n+1)$ và $4^n$;
- đếm các đường đi trên lưới tránh một đường thẳng bằng nguyên lý phản xạ, và giải bài toán lá phiếu;
- tính các hệ số nhị thức theo môđun một số nguyên tố bằng định lý Lucas, và giải thích hình mẫu của tam giác theo môđun 2.

## Kiến thức cần có

Bạn cần Chương 2: [[combination|tổ hợp]], công thức $\binom{n}{k} = n!/(k!\,(n-k)!)$ của @thm:count-combinations, và các đường đi trên lưới của Mục 2.2. Bạn cần Chương 1 cho [[sum-rule|quy tắc cộng]], [[bijective-proof|chứng minh song ánh]] và [[double-counting|đếm bằng hai cách]]. Từ F1 Chương 7, bạn cần các [[binomial-coefficient|hệ số nhị thức]] định nghĩa bằng quy tắc Pascal, [[pascal-triangle|tam giác Pascal]] và định lý nhị thức. Mục 6 dùng đồng dư theo môđun một số nguyên tố của F1 Chương 9.
