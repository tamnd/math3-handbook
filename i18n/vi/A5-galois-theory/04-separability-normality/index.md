---
title: Tính tách được và tính chuẩn tắc
source: content/A5-galois-theory/04-separability-normality/index.md
source_hash: "68882f33"
translator: agent
reviewed_by: ""
---

Chương 2 đã đếm các tự đẳng cấu của một trường phân rã, và @thm:splf-aut-bound cho $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$ khi các nghiệm của $f$ phân biệt. Có hai điều có thể làm hỏng đẳng thức này. Đa thức có thể có một nghiệm lặp, nên có ít nghiệm hơn để hoán vị. Hoặc trường có thể chứa một số nghiệm của một đa thức bất khả quy và thiếu các nghiệm khác, như $\mathbb{Q}(\sqrt[3]{2})$ chứa một căn bậc ba của 2 và thiếu hai căn còn lại. Chương này đặt tên cho hai điều kiện loại trừ các trường hợp đó: tách được và chuẩn tắc.

Nghiệm lặp là chủ đề của ba mục đầu. Trên $\mathbb{R}$, một nghiệm kép là một điểm mà đồ thị chạm trục hoành, và tại đó đạo hàm cũng bằng 0 (@fig:sepn-opening). Trên một trường bất kỳ, ta chép lại quy tắc tính đạo hàm của một đa thức và bỏ đi các giới hạn. Khi đó một nghiệm là nghiệm bội đúng khi nó cũng là nghiệm của $f'$, và ước chung lớn nhất của $f$ và $f'$ tìm ra các nghiệm bội mà không cần tìm nghiệm nào.

::: figure fig:sepn-opening {fig=a5-sepn-opening width=0.95}
Trái: đồ thị của $f = x^3 - 3x + 2 = (x - 1)^2(x + 2)$, vẽ với một nửa chiều cao. Nó cắt trục hoành tại $-2$ và chạm trục tại nghiệm kép 1. Phải: đồ thị của $f' = 3x^2 - 3$, vẽ với một phần ba chiều cao, bằng 0 tại $-1$ và tại 1. Đường nét đứt đánh dấu nghiệm chung 1 của $f$ và $f'$.
:::

Trong đặc số 0, một đa thức bất khả quy không bao giờ có nghiệm lặp. Trong đặc số $p$ thì có thể: trên trường $\mathbb{F}_p(t)$ các hàm phân thức, $x^p - t$ bất khả quy và có một nghiệm bội $p$. Các trường mà điều này không thể xảy ra được gọi là hoàn chỉnh, và các trường hữu hạn nằm trong số đó.

Ba mục cuối chuyển sang các mở rộng chuẩn tắc, tức những mở rộng mà trong đó một đa thức bất khả quy có một nghiệm thì có mọi nghiệm. Chúng chính là các trường phân rã. Khi đó một phép đếm các phép nhúng cho thấy $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$ đúng khi và chỉ khi $L/K$ chuẩn tắc và tách được. Đây là các mở rộng mà Chương 6 gọi là mở rộng Galois. Chương này kết thúc với định lý phần tử nguyên thủy: một mở rộng hữu hạn tách được được sinh bởi một phần tử, chẳng hạn $\sqrt 2 + \sqrt 3$ với $\mathbb{Q}(\sqrt 2, \sqrt 3)$.

## Mục tiêu

Sau chương này bạn có thể:

- tính đạo hàm hình thức của một đa thức trên một trường bất kỳ, và tìm các nghiệm bội của nó từ $\gcd(f, f')$;
- quyết định một đa thức bất khả quy có tách được hay không, và cho một đa thức không tách được trên $\mathbb{F}_p(t)$;
- chứng minh rằng các trường đặc số 0 và các trường hữu hạn là hoàn chỉnh;
- quyết định một mở rộng có chuẩn tắc hay không, và tìm bao đóng chuẩn tắc của một mở rộng hữu hạn;
- đếm các phép nhúng của một mở rộng hữu hạn vào một trường lớn, và dùng phép đếm đó để kiểm tra tính tách được và tính chuẩn tắc;
- tìm một phần tử nguyên thủy của một mở rộng hữu hạn tách được, và giải thích vì sao $\mathbb{F}_p(s, t)/\mathbb{F}_p(s^p, t^p)$ không có phần tử nguyên thủy nào.

## Kiến thức cần có

Từ Chương 1, bạn cần [[element-minimal-polynomial|đa thức tối tiểu của một phần tử]], bậc của $K(\alpha)$ (@thm:fext-degree-minpoly) và công thức tháp cùng hệ quả của nó (@cor:fext-degree-divides). Từ Chương 2, bạn cần [[splitting-field|trường phân rã]], việc mở rộng các đẳng cấu (@thm:splf-extension, @thm:splf-uniqueness) và chặn trên của số tự đẳng cấu (@thm:splf-aut-bound). Từ A4, bạn cần [[characteristic|đặc số]] của một trường, [[frobenius-map|ánh xạ Frobenius]] (@prop:idom-frobenius-hom) và trường các thương $\mathbb{F}_p(t)$. Từ S17, bạn cần [[polynomial-gcd|ước chung lớn nhất của hai đa thức]] và thuật toán Euclid (@thm:pdiv-euclid). Đạo hàm của giải tích là mô hình cho đạo hàm hình thức của chương này.
