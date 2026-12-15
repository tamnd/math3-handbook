---
title: Bài tập
source: content/T1-elementary-number-theory/09-diophantine/exercises.md
source_hash: "1391e313"
translator: agent
reviewed_by: ""
---

::: exercise exr:dio-factor {level=1}
Tìm mọi nghiệm nguyên dương của $x^2 - y^2 = 45$. Sau đó tìm mọi nghiệm nguyên dương của $xy = 2x + 3y$.
:::

::: exercise exr:dio-leg {level=1}
Tìm mọi bộ ba Pythagore có một cạnh góc vuông bằng 12. Sau đó tìm mọi bộ ba nguyên thủy có một cạnh góc vuông bằng 15.
:::

::: exercise exr:dio-4n3 {level=1}
Chứng tỏ rằng $x^2 + y^2 = 4n + 3$ không có nghiệm nguyên. Sau đó chứng tỏ rằng $x^2 + y^2 + z^2 = 8n + 7$ không có nghiệm nguyên.
:::

::: exercise exr:dio-cubes-mod-9 {level=1}
Chứng tỏ rằng $x^3 + y^3 + z^3 = 9n \pm 4$ không có nghiệm nguyên.
:::

::: exercise exr:dio-hyp-leg {level=2}
Tìm mọi bộ ba nguyên thủy $(a, b, c)$, với $b$ chẵn, mà $c - b = 1$. Sau đó tìm mọi bộ ba Pythagore mà $c - a = 2$, và xác định xem bộ nào trong số đó là nguyên thủy.
:::

::: exercise exr:dio-sum-cube {level=2}
Chứng tỏ rằng $x^2 + y^2 = z^3$ có vô số nghiệm nguyên dương với $\gcd(x, y) = 1$. Gợi ý: khai triển $(a + bi)^3$.
:::

::: exercise exr:dio-ellipse-points {level=2}
Tìm mọi điểm hữu tỉ của elip $x^2 + 3y^2 = 1$ bằng phương pháp của @prop:dio-conic-line. Điểm nào ứng với $t = 1$?
:::

::: exercise exr:dio-congruent {level=2}
Kiểm tra rằng các tam giác của @fig:dio-right-triangle có cạnh huyền và diện tích như đã nêu. Chứng tỏ rằng $n$ và $nk^2$ hoặc cùng là số đồng dư, hoặc cùng không phải. Sau đó giải thích vì sao 1, 4 và 9 không phải là số đồng dư.
:::

::: exercise exr:dio-legendre-apply {level=2}
Dùng @thm:dio-legendre để xác định phương trình nào trong các phương trình $x^2 + y^2 = 13z^2$, $x^2 + y^2 = 7z^2$ và $x^2 + 2y^2 = 11z^2$ có nghiệm khác không. Tìm một nghiệm khi nghiệm tồn tại.
:::

::: exercise exr:dio-rational-slope {level=2}
Dùng các đường thẳng đi qua $(-1, 0)$ để tìm mọi điểm hữu tỉ của $x^2 - 2y^2 = 1$. Chứng tỏ rằng $t = p/q$ với $q^2 - 2p^2 = \pm 1$ cho một điểm nguyên, và tìm các điểm ứng với $t = 2/3$ và $t = 5/7$.
:::

::: exercise exr:dio-three-z {level=3}
Chứng minh bằng phương pháp xuống thang, không dùng @thm:dio-legendre, rằng $x^2 + y^2 = 3z^2$ không có nghiệm nguyên nào khác $(0, 0, 0)$.
:::

::: exercise exr:dio-cube-plus-one {level=3}
Dùng tính phân tích duy nhất của $\mathbb{Z}[i]$ (@sec:sqs-gaussian) để chứng tỏ rằng $y^2 = x^3 - 1$ chỉ có một nghiệm nguyên là $(1, 0)$. Đây là trường hợp $m = 3$ của định lý Lebesgue.
:::

::: exercise exr:dio-berggren {level=3}
Cho $(a, b, c)$ là một bộ ba nguyên thủy với $a$ lẻ, khác $(3, 4, 5)$. Đặt $a' = a + 2b - 2c$, $b' = 2a + b - 2c$ và $c' = 3c - 2a - 2b$.

1. Chứng tỏ rằng $A(a, b, c) = B(a, -b, c)$ và $C(a, b, c) = B(-a, b, c)$, và rằng $B(a', b', c') = (a, b, c)$.
2. Chứng tỏ rằng $a'^2 + b'^2 = c'^2$ và $0 < c' < c$.
3. Chứng tỏ rằng $a'$ lẻ, rằng $b' \neq 0$, và rằng $a'$ và $b'$ không cùng âm.
4. Kết luận rằng mọi bộ ba nguyên thủy với $a$ lẻ đều xuất hiện trong cây đúng một lần.
:::

::: exercise exr:dio-sqrt-minus-two {level=3}
Chứng minh phép chia có dư trong $\mathbb{Z}[\sqrt{-2}]$ với $N(\rho) \leq \frac34 N(\beta)$. Sau đó chứng minh bổ đề Euclid và tính phân tích duy nhất trong $\mathbb{Z}[\sqrt{-2}]$, và chứng minh rằng tích của hai phần tử nguyên tố cùng nhau là một lập phương chỉ khi mỗi phần tử là một lập phương, sai khác một dấu.
:::

::: exercise exr:dio-catalan {level=4 source=mihailescu2004}
Phát biểu giả thuyết Catalan ở dạng được Mihăilescu chứng minh. Giải thích vì sao trường hợp có một số mũ bằng 2 quy về các phương trình giống như trong @sec:dio-cubic, và mô tả công cụ chính trong chứng minh của Mihăilescu.
:::

::: exercise exr:dio-wiles {level=4 source=wiles1995}
Phát biểu định lý chính trong bài báo của Wiles về các đường cong elliptic nửa ổn định. Giải thích vì sao nó kéo theo định lý lớn Fermat thông qua đường cong Frey, và bài báo của Taylor và Wiles đóng góp điều gì.
:::

::: exercise exr:dio-mordell-table {level=2 compute=true}
Dùng `Search` để liệt kê các điểm nguyên của $y^2 = x^3 + k$ với $0 < |k| \leq 50$ và $|x| \leq 10^4$. Với bao nhiêu giá trị $k$ thì danh sách rỗng? Giá trị $k$ nào có nhiều điểm nhất, và giá trị nào có điểm với $x$ lớn nhất?
:::
