---
title: Bài tập
source: content/D3-graph-theory/03-factors/exercises.md
source_hash: "a830cf10"
translator: agent
reviewed_by: ""
---

::: exercise exr:fctr-small {level=1}
1. Tìm một phân tích 1-nhân tử của $K_4$ và của $K_{3,3}$.
2. Chứng minh rằng mọi 2-nhân tử của $K_5$ là một chu trình Hamilton, và tìm một phân tích Hamilton của $K_5$.
3. Chứng minh rằng không cặp ghép hoàn hảo nào của $K_4$ tránh được ba cạnh của một tam giác. Vậy con số hai trong @thm:fctr-schonberger không thể nâng lên ba.
:::

::: exercise exr:fctr-figures {level=1 compute=true}
Dùng `examples/D3/factors` để kiểm tra các hình của chương này.

1. In ra `Walecki(3)` và so sánh các chu trình với @fig:fctr-walecki.
2. Dựng khối bát diện của @fig:fctr-euler-split và chia nó bằng `TwoFactorization`. Kết quả có phải là phân tích nhân tử của @fig:fctr-two-factor không?
3. Chạy `FFactor` trên đồ thị Petersen với $f(v) = 1$ và với $f(v) = 2$ với mọi $v$, và kiểm tra bậc của các nhân tử.
:::

::: exercise exr:fctr-claw-check {level=1}
Những đồ thị nào sau đây không chứa vuốt: chu trình $C_n$, đồ thị đầy đủ $K_n$, đồ thị hai phía đầy đủ $K_{2,2}$, hình lập phương $Q_3$, và đồ thị đường của $K_4$?
:::

::: exercise exr:fctr-count-k6 {level=2}
Chứng minh rằng $K_6$ có đúng sáu phân tích 1-nhân tử. Trước hết hãy đếm các cặp ghép hoàn hảo chứa cạnh $01$, rồi đếm các phân tích 1-nhân tử của $K_6$ bỏ đi một cặp ghép như vậy.
:::

::: exercise exr:fctr-hamiltonian-cubic {level=2}
Chứng minh rằng mọi đồ thị bậc ba có một chu trình Hamilton đều phân tích được thành 1-nhân tử.
:::

::: exercise exr:fctr-gadget-count {level=2}
Giả sử $f(v) \le \deg_G(v)$ với mọi $v$. Chứng minh rằng mỗi $f$-nhân tử của $G$ đến từ đúng $\prod_v (\deg_G(v) - f(v))!$ cặp ghép hoàn hảo của $G_f$ trong chứng minh của @thm:fctr-gadget. Có bao nhiêu cặp ghép hoàn hảo của $G_f$ ứng với một cặp ghép hoàn hảo của một đồ thị bậc ba có $n$ đỉnh?
:::

::: exercise exr:fctr-claw-critical {level=2}
Chứng minh rằng mọi đồ thị 2-liên thông không chứa vuốt có số đỉnh lẻ đều tới hạn nhân tử (@def:gmat-factor-critical).
:::

::: exercise exr:fctr-paths-two {level=2}
Cho $H$ là một đồ thị liên thông có số cạnh chẵn. Chứng minh rằng các cạnh của $H$ chia được thành các đường đi độ dài 2. Dùng @thm:fctr-sumner cho đồ thị đường của $H$.
:::

::: exercise exr:fctr-erdos-gallai-small {level=2 compute=true}
Dùng @thm:fctr-erdos-gallai để quyết định dãy nào sau đây là dãy bậc của một đồ thị đơn: $3, 3, 2, 2, 2$; $\ 5, 5, 4, 3, 2, 1$; $\ 3, 3, 3, 3, 3, 3$. Vẽ một đồ thị khi có. Sau đó kiểm tra các câu trả lời của bạn bằng `FFactor` trên $K_n$.
:::

::: exercise exr:fctr-plesnik-sharp {level=3}
Cho $r \ge 3$ lẻ. Dựng một đồ thị $r$-chính quy, $(r - 2)$-liên thông cạnh, có số đỉnh chẵn và không có cặp ghép hoàn hảo. Vậy độ liên thông cạnh trong @thm:fctr-regular-edge-connected không thể hạ thấp. Bắt đầu từ @fig:tutte-odd, chính là trường hợp $r = 3$.
:::

::: exercise exr:fctr-bipartite-coloring {level=3}
1. Chứng minh rằng một đa đồ thị hai phía có bậc lớn nhất $\Delta$ là một đồ thị con của một đa đồ thị hai phía $\Delta$-chính quy.
2. Suy ra định lý tô màu cạnh của Kőnig: mọi đa đồ thị hai phía đều có một cách tô màu cạnh bằng $\Delta$ màu.
:::

::: exercise exr:fctr-petersen-paper {level=4}
Đọc phần đầu của [@petersen1891]. Petersen nghiên cứu đồ thị để trả lời một câu hỏi về đa thức. Hãy giải thích mối liên hệ, và vì sao một đồ thị con bao trùm được gọi là một nhân tử.
:::

::: exercise exr:fctr-tutte-paper {level=4}
Chứng minh chiều cần trong @thm:fctr-f-factor: cho $H$ là một $f$-nhân tử, và chứng minh rằng mỗi thành phần lẻ $C$ của $G - S - T$ có một cạnh của $H$ tới $S$ hoặc một cạnh của $G - H$ tới $T$. Sau đó đọc cách [@tutte1954] chứng minh chiều đủ từ khối ghép.
:::

::: exercise exr:fctr-sumner-square {level=4}
*Bình phương* $G^2$ của một đồ thị $G$ có các đỉnh của $G$, và hai đỉnh kề nhau khi khoảng cách của chúng trong $G$ là 1 hoặc 2. Sumner chứng minh trong [@sumner1974] rằng bình phương của một đồ thị liên thông có số đỉnh chẵn có một cặp ghép hoàn hảo.

1. Chứng minh rằng bình phương của một đồ thị liên thông có thể chứa vuốt, nên kết quả này không suy ra từ @thm:fctr-sumner.
2. Chứng minh định lý. Lấy một cây bao trùm, và ghép một lá có độ sâu lớn nhất với một đỉnh anh em hoặc với đỉnh cha của nó.
:::
