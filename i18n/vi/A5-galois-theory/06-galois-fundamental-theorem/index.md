---
title: Định lý cơ bản của lý thuyết Galois
source: content/A5-galois-theory/06-galois-fundamental-theorem/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trường $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ có bốn tự đẳng cấu trên $\mathbb{Q}$, và có năm trường nằm giữa $\mathbb{Q}$ và $L$. Nhóm gồm bốn tự đẳng cấu có năm nhóm con. Đây không phải là sự trùng hợp. Mỗi nhóm con giữ cố định một số phần tử của $L$, và các phần tử này tạo thành một trong năm trường. Mỗi trường được giữ cố định bởi một số tự đẳng cấu, và chúng tạo thành một trong năm nhóm con. Hai ánh xạ là ngược của nhau, và chúng lật ngược hình vẽ các nhóm con (@fig:ftgt-opening).

::: figure fig:ftgt-opening {fig=a5-ftgt-opening width=0.95}
Trái: năm nhóm con của $V_4 = \operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q})$, với nhóm tầm thường ở trên cùng. Phải: năm trường nằm giữa $\mathbb{Q}$ và $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, với $L$ ở trên cùng. Một nhóm con $H$ đi tới trường $L^H$ gồm các phần tử mà nó giữ cố định, và một trường $E$ đi tới nhóm $\operatorname{Gal}(L/E)$ gồm các tự đẳng cấu giữ cố định nó. Mỗi cạnh được ghi số 2, là một chỉ số ở bên trái và một bậc ở bên phải.
:::

Định lý cơ bản nói rằng điều tương tự xảy ra với mọi mở rộng hữu hạn chuẩn tắc và tách được. Các mở rộng này là các mở rộng Galois, và các nhóm tự đẳng cấu của chúng là các nhóm Galois. Khi đó các trường trung gian của một mở rộng Galois tương ứng một đối một với các nhóm con của một nhóm hữu hạn. Bậc trở thành chỉ số, và các trường Galois trên trường cơ sở trở thành các nhóm con chuẩn tắc. Một câu hỏi về trường, chẳng hạn “có một trường bậc 2 trên $\mathbb{Q}$ nằm trong $L$ không?”, trở thành một câu hỏi về một nhóm hữu hạn. Ta có thể trả lời nó bằng cách liệt kê các nhóm con.

Chứng minh cần hai công cụ. Công cụ thứ nhất là định lý Dedekind rằng các tự đẳng cấu phân biệt thì độc lập tuyến tính. Công cụ thứ hai là định lý Artin rằng một nhóm hữu hạn $H$ các tự đẳng cấu của $L$ giữ cố định một trường $L^H$ với $[L : L^H] = \lvert H\rvert$. Với chúng, phép đếm tự đẳng cấu của Chương 4 trở thành bốn định nghĩa tương đương của một mở rộng Galois, và định lý cơ bản suy ra trong một trang.

Sau đó là các ví dụ. Các trường của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ và của $\mathbb{Q}(\sqrt[3]{2}, \omega)$, với $\omega = e^{2\pi i/3}$, được liệt kê cùng một phần tử sinh và một đa thức tối tiểu cho mỗi trường, tìm bằng một tổng trên một quỹ đạo. Trường phân rã của $x^4 - 2$, có bậc 8 và có nhóm nhị diện làm nhóm Galois, có mười trường trung gian, và ta tìm cả mười. Chương kết thúc với ba hệ quả. Nó chứng minh định lý cơ bản của đại số từ định lý Sylow, và nó hoàn tất tiêu chuẩn cho các số dựng được mà Chương 3 còn bỏ ngỏ. Cuối cùng, nó tính nhóm Galois của các trường hợp thành.

## Mục tiêu

Sau chương này bạn có thể:

- tính nhóm Galois của một trường phân rã như một nhóm hoán vị các nghiệm, và cho biết nó có tác động bắc cầu hay không;
- tìm trường cố định của một nhóm con, và dùng định lý Artin để tìm bậc của nó;
- quyết định một mở rộng hữu hạn có là Galois hay không bằng một trong bốn điều kiện tương đương;
- phát biểu và chứng minh định lý cơ bản, và dùng nó để liệt kê mọi trường trung gian của một mở rộng Galois;
- tìm một phần tử sinh và một đa thức tối tiểu cho mỗi trường trung gian bằng một tổng trên một quỹ đạo;
- quyết định những trường trung gian nào là Galois trên trường cơ sở, và tìm nhóm Galois của chúng như các nhóm thương;
- chứng minh định lý cơ bản của đại số, và tiêu chuẩn cho các số dựng được, từ định lý cơ bản.

## Kiến thức cần có

Từ Chương 1, bạn cần [[intermediate-field|các trường trung gian]], công thức tháp (@cor:fext-degree-divides) và [[compositum|trường hợp thành]] (@def:fext-compositum). Từ Chương 2, bạn cần [[splitting-field|trường phân rã]], sự mở rộng các đẳng cấu (@thm:splf-extension) và nhóm tự đẳng cấu $\operatorname{Aut}(L/K)$ cùng chặn trên của nó (@thm:splf-aut-bound). Từ Chương 3, bạn cần các tháp căn bậc hai của @thm:rcc-tower, bậc của $\zeta_p$ (@lem:rcc-prime-power) và thất giác đều (@prop:rcc-heptagon). Từ Chương 4, bạn cần [[normal-extension|mở rộng chuẩn tắc]] và [[separable-extension|mở rộng tách được]], phép đếm tự đẳng cấu trong @prop:sepn-aut-equality, định lý phần tử nguyên thủy (@thm:sepn-primitive-element) và bao đóng chuẩn tắc (@def:sepn-normal-closure). Từ Chương 5, bạn cần tự đẳng cấu Frobenius của một trường hữu hạn. Từ A3, bạn cần [[normal-subgroup|các nhóm con chuẩn tắc]], [[subgroup-lattice|dàn các nhóm con]], định lý Lagrange (@thm:cos-lagrange), định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), [[transitive-action|tác động bắc cầu]], phép liên hợp (@def:hom-conjugation), các nhóm nhị diện (@def:grp-dihedral), các định lý Sylow (@thm:syl-first) và chuỗi của một [[p-group|p-nhóm]] (@prop:jh-p-group-series). Từ N1, bạn cần định lý giá trị trung gian (@thm:intermediate-value), và S23 phát biểu định lý cơ bản của đại số (@thm:fta-fundamental). Từ đại số tuyến tính, bạn cần sự kiện $n$ phương trình tuyến tính thuần nhất với nhiều hơn $n$ ẩn có một nghiệm khác không.
