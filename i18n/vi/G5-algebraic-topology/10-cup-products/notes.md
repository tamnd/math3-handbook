---
title: "Ghi chú"
source: content/G5-algebraic-topology/10-cup-products/notes.md
source_hash: "b2b4db36"
translator: agent
reviewed_by: ""
---

## Lịch sử

Künneth đã tính các số Betti của một tích các đa tạp vào năm 1923 [@kunneth1923] và phần xoắn của nó vào năm 1924 [@kunneth1924], tức dạng đồng điều của @thm:cup-kunneth. Phép nhân trên đối đồng điều chỉ đến sau khi bản thân đối đồng điều ra đời. Alexander định nghĩa nó vào năm 1936 [@alexander1936], với một tích các đối xích mà ông gọi là vành liên thông. Bài báo năm 1938 của Whitney [@whitney1938b] đưa ra công thức @eq:cup-cup với các mặt trước và các mặt sau, tích cap và cái tên tích cup.

Hopf định nghĩa bất biến của ông cho các ánh xạ $S^3 \to S^2$ vào năm 1931 [@hopf1931], như số móc nối của các nghịch ảnh của hai điểm. Ông chứng tỏ rằng ánh xạ của ông có bất biến $1$, ánh xạ đầu tiên giữa các mặt cầu khác số chiều mà không đồng luân không. Định nghĩa bằng bình phương cup trong $C_f$ chỉ đến sau tích cup. Borsuk chứng minh định lý về các điểm xuyên tâm đối vào năm 1933 [@borsuk1933], kèm một nhận xét rằng Ulam đã phỏng đoán nó. Stone và Tukey chứng minh định lý bánh mì kẹp thịt cho các độ đo trong mọi số chiều vào năm 1942 [@stonetukey1942].

## Đi tiếp từ đây

Chương 11 ghép tích cup với tích cap của @exr:cup-whitney1938b và chứng minh đối ngẫu Poincaré. Ở đó tích $H^k \times H^{n-k} \to H^n$ của một đa tạp đóng định hướng được là một phép ghép cặp hoàn hảo, như @prop:cup-surfaces cho thấy với $M_g$, và tích cup trở thành giao của các chu trình trong @fig:cup-intersection. Trên một đa tạp trơn, tích ngoài của các dạng vi phân cảm sinh tích cup với hệ số thực [@bott1982].

Trong Mathlib [@mathlib2026], đại số ngoài của @prop:cup-tn là `ExteriorAlgebra`, và quy tắc $\alpha_i^2 = 0$ là `ExteriorAlgebra.ι_sq_zero`, mà @exr:cup-lean-square sử dụng. Phân bậc của $H^*(X; R)$ khớp với `GradedAlgebra`, một phân tích tổng trực tiếp trong của một vành. Lớp đó không mang quy tắc dấu nào, nên tính giao hoán phân bậc phải được phát biểu riêng. Đối đồng điều kỳ dị và tích cup, công thức Künneth và các định lý về không gian xạ ảnh, ánh xạ xuyên tâm đối và bất biến Hopf hiện chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Section 3.2] trình bày tích cup như chương này, và chứng minh công thức Künneth cùng dạng Tor của nó trong Mục 3.B của ông. Mục 4.B của ông trình bày bất biến Hopf. Massey [@massey1991] định nghĩa các tích bằng các xích tế bào, với nhiều phép tính trên các mặt và các không gian xạ ảnh. Bott và Tu [@bott1982] dựng vành từ các dạng vi phân, ở đó các tích là các tích ngoài của A2.
