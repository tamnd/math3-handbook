---
title: Tóm tắt
source: content/D1-discrete-mathematics/04-pigeonhole/summary.md
source_hash: "0b3c2039"
translator: agent
reviewed_by: ""
---

- Không có ánh xạ nào từ một tập $n + 1$ phần tử vào một tập $n$ phần tử là đơn ánh (@thm:pigeonhole). Chứng minh cộng số phần tử của các thớ theo quy tắc cộng. Nguyên lý chứng minh rằng có hai vật cùng một hộp mà không nói đó là những vật nào.
- Khi $m$ vật được xếp vào $n$ hộp, có một hộp chứa ít nhất $\lceil m/n \rceil$ vật (@thm:pigeonhole-general), và chặn này là tốt nhất. Đây chính là sự kiện có một số không nhỏ hơn trung bình (@prop:pig-average), áp dụng cho các số nguyên.
- Cái khéo nằm ở cách chọn hộp. Số dư cho một khối có tổng chia hết cho $n$ (@prop:pig-block-sum). Phần lẻ cho một cặp ước trong $n + 1$ số từ $\{1, \dots, 2n\}$ (@prop:divisor-pair). Các hình vuông nhỏ cho hai điểm gần nhau (@ex:pig-square-points).
- Với mỗi số thực $\alpha$ và mỗi $n \ge 1$, có $1 \le q \le n$ và $p$ với $\lvert q\alpha - p \rvert \le 1/(n + 1)$ (@thm:dirichlet-approximation). Do đó một số vô tỉ có vô số phân số $p/q$ cách nó không quá $1/q^2$ (@cor:pig-dirichlet-infinite), còn một số hữu tỉ chỉ có hữu hạn phân số như vậy.
- Mọi dãy gồm $rs + 1$ số đôi một khác nhau đều có một dãy con tăng độ dài $r + 1$ hoặc một dãy con giảm độ dài $s + 1$ (@thm:erdos-szekeres). Chứng minh gán cho mỗi số hạng một nhãn là một cặp độ dài, và các khối gồm những đoạn giảm cho thấy $rs$ số hạng là không đủ.
- Sắp xếp patience tìm một dãy con tăng dài nhất trong thời gian $O(N \log N)$: số chồng bài là độ dài của dãy con đó (@alg:patience-sorting, @prop:patience-sorting). Một hoán vị ngẫu nhiên của $N$ số có dãy con tăng dài nhất với độ dài khoảng $2\sqrt{N}$, trong khi định lý chỉ bảo đảm $\sqrt{N}$.
- Nếu vô hạn vật được xếp vào hữu hạn hộp, có một hộp chứa vô hạn vật (@thm:pigeonhole-infinite). Dùng lặp đi lặp lại, điều này cho mọi dãy số thực một dãy con đơn điệu (@prop:pig-infinite-monotone), đó là khuôn mẫu của định lý Ramsey vô hạn ở Chương 14.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lceil x \rceil$ | phần nguyên trên của $x$, số nguyên nhỏ nhất không nhỏ hơn $x$ | @sec:general-form |
| $\lfloor x \rfloor$ | phần nguyên của $x$, số nguyên lớn nhất không vượt quá $x$ | @sec:dirichlet-approximation |
