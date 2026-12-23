---
title: "Định lý hồi quy bội Furstenberg"
source: content/N16-ergodic-theory/11-multiple-recurrence/index.md
source_hash: "642c0c60"
translator: agent
reviewed_by: ""
---

Hãy chọn càng nhiều số càng tốt trong các số $1, \dots, N$, nhưng không bao giờ có ba số lập thành cấp số cộng. Với $N = 27$ cách chọn tốt nhất có $11$ số. Tỉ lệ các số được chọn có nhất thiết dần tới $0$ không, với ba số hạng và với mỗi độ dài khác? Szemerédi đã chứng minh điều này năm 1975 [@szemeredi1975]. Hai năm sau Furstenberg chứng minh lại nó bằng các lần quay lại của một tập trong một hệ bảo toàn độ đo [@furstenberg1977].

Chương này là cột mốc của cả tập sách. Nó trình bày đầy đủ chứng minh của Furstenberg. Bạn đọc chỉ quan tâm tới ba số hạng có thể dừng lại sau @sec:fmr-roth.

::: figure fig:fmr-opening {fig=n16-fmr-opening width=0.95 panels=2}
Số phần tử lớn nhất $r_3(N)$ của một tập con của $\{1, \dots, N\}$ không có cấp số cộng ba số hạng. Trái: các giá trị với $N \le 27$. Phải: một tập lớn nhất cho mỗi $N$ mà tại đó giá trị tăng.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tính mật độ trên và mật độ Banach trên của một tập các số nguyên;
- biến một tập các số nguyên thành một hệ, và biến một cấp số cộng thành một sự quay lại bội;
- chứng minh sự hồi quy bội cho các hệ compact, cho các hệ trộn yếu, và cho ba số hạng trong mọi hệ;
- nói khi nào một mở rộng là trộn yếu hoặc compact, và chứng minh rằng sự hồi quy bội đi lên qua cả hai loại;
- chứng minh các định lý của Furstenberg và Szemerédi, cùng dạng hữu hạn;
- xây dựng các tập lớn không có cấp số cộng ba số hạng, và tính $r_3(N)$ với $N$ nhỏ.

## Kiến thức cần có

Bạn cần Chương 10, trước hết là các độ đo có điều kiện (@thm:edc-disintegration) và phép nối $\mu \times_{\mathcal{Y}} \mu$ (@sec:edc-relative). Từ Chương 2 bạn cần định lý van der Waerden (@cor:prc-vdw-finite), từ Chương 4 cần @thm:wmx-multiple và @lem:wmx-van-der-corput. Từ Chương 7 bạn cần nhân tử Kronecker (@prop:kpm-splitting), và từ Chương 3 cần định lý ergodic trung bình (@thm:bkh-von-neumann). @sec:fmr-dichotomy dùng bổ đề Zorn (@thm:fld-zorn).

Ta viết $Uf = f \circ T$ và $T^{-n}A = \{ x : T^n x \in A \}$. Một cấp số cộng $k$ số hạng là một tập $a, a + n, \dots, a + (k-1)n$ với $n \ge 1$.
