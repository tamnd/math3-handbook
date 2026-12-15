---
title: Cấp và căn nguyên thủy
source: content/T1-elementary-number-theory/02-primitive-roots/index.md
source_hash: "ab8abc61"
translator: agent
reviewed_by: ""
---

Hãy tính các lũy thừa của 2 modulo 11: $1, 2, 4, 8, 5, 10, 9, 7, 3, 6$, và sau đó $2^{10} \equiv 1$ bắt đầu lại danh sách. Mỗi phần tử trong mười phần tử khả nghịch modulo 11 xuất hiện một lần. Hãy vẽ các phần tử khả nghịch trên một mặt đồng hồ và nối mỗi lũy thừa với lũy thừa tiếp theo, như trong @fig:ord-opening. Đường đi qua mọi phần tử khả nghịch và khép kín. Các lũy thừa của 3 thì khác: $1, 3, 9, 5, 4$, và sau đó $3^5 \equiv 1$. Chúng chỉ đi qua một nửa số phần tử khả nghịch.

::: figure fig:ord-opening {fig=t1-ord-opening width=0.45}
Các lũy thừa của 2 modulo 11. Một mũi tên đi từ mỗi lũy thừa $2^k$ tới $2^{k+1}$. Đường đi $1, 2, 4, 8, 5, 10, 9, 7, 3, 6$ đi qua cả mười phần tử khả nghịch và trở về 1, nên mọi phần tử khả nghịch đều là một lũy thừa của 2.
:::

Định lý Euler nói rằng $a^{\varphi(n)} \equiv 1 \pmod n$ với mỗi phần tử khả nghịch $a$. Chương này hỏi về số mũ nhỏ nhất cho 1, cấp của $a$. Một phần tử khả nghịch có cấp lớn nhất có thể, $\varphi(n)$, là một căn nguyên thủy, và 2 là một căn nguyên thủy modulo 11. Khi đó mọi phần tử khả nghịch là một lũy thừa của nó, và số mũ hoạt động như một lôgarit. Tích của các phần tử khả nghịch trở thành tổng của các số mũ, và một phương trình đồng dư $x^k \equiv a$ trở thành một phương trình đồng dư bậc nhất.

Định lý chính cho biết những môđun nào có căn nguyên thủy: 2, 4, các lũy thừa của số nguyên tố lẻ và hai lần các lũy thừa đó. Chứng minh cho một số nguyên tố dùng chặn của Lagrange cho số nghiệm từ Chương 1. Sau đó chương chuyển sang các ứng dụng. Chỉ số giải các phương trình đồng dư lũy thừa, phương pháp bước nhỏ bước lớn tính chúng nhanh, và trao đổi khóa Diffie-Hellman dựa trên niềm tin rằng không thể tính chúng nhanh với các số nguyên tố lớn. Hàm Carmichael cho số mũ tốt nhất với các môđun không có căn nguyên thủy. Chu kỳ của số thập phân $1/p$ là cấp của 10 modulo $p$, điều này dẫn tới giả thuyết Artin, vẫn còn mở sau một thế kỷ.

## Mục tiêu

Sau chương này, bạn có thể:

- tính cấp của một phần tử khả nghịch, và dùng sự kiện rằng nó chia hết mọi số mũ cho 1;
- đếm các phần tử khả nghịch có mỗi cấp modulo một số nguyên tố, và chứng minh rằng mọi số nguyên tố đều có căn nguyên thủy;
- kiểm tra một số có là căn nguyên thủy hay không, và tìm căn nguyên thủy nhỏ nhất bằng một chương trình;
- xác định những môđun nào có căn nguyên thủy, và mô tả các phần tử khả nghịch modulo $2^k$;
- dùng chỉ số để giải các phương trình đồng dư $x^k \equiv a$ và $a^x \equiv b$, và xác định những phần tử khả nghịch nào là lũy thừa bậc $k$;
- tính một lôgarit rời rạc với khoảng $2\sqrt{p}$ phép nhân, và giải thích trao đổi khóa Diffie-Hellman;
- tính hàm Carmichael và chu kỳ của số thập phân $1/n$.

## Kiến thức cần có

Từ Chương 1, bạn cần [[unit-mod-n|các phần tử khả nghịch modulo n]], [[reduced-residue-system|hệ thặng dư thu gọn]], [[lagrange-root-bound|định lý Lagrange về phương trình đồng dư đa thức]], định lý phần dư Trung Hoa như một ánh xạ (@thm:zn-crt-map), phương trình đồng dư bậc nhất (@thm:zn-linear-congruence) và [[modular-exponentiation|bình phương lặp]]. Từ F1, Chương 9, bạn cần [[euler-phi|hàm phi Euler]] và [[euler-theorem|định lý Euler]]. Bạn cũng cần [[least-common-multiple|bội chung nhỏ nhất]] (F1, Chương 8) và định lý nhị thức.
