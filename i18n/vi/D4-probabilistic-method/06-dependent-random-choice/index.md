---
title: Lựa chọn ngẫu nhiên phụ thuộc
source: content/D4-probabilistic-method/06-dependent-random-choice/index.md
source_hash: "8d12d1f1"
translator: agent
reviewed_by: ""
---

Một đồ thị hai phía có hai phần $X$ và $Y$, mỗi phần 12 đỉnh, và mỗi cặp $x, y$ là một cạnh với xác suất $1/2$. Ta có tìm được một tập lớn $U$ trong $X$ mà hai đỉnh bất kỳ của nó có nhiều đỉnh kề chung không? Trong một đồ thị dày tổng quát, có những cặp có ít đỉnh kề chung, và một tập con ngẫu nhiên của $X$ chứa nhiều cặp như vậy. @fig:drch-opening cho thấy một cách tốt hơn.

::: figure fig:drch-opening {fig=d4-drch-opening width=1}
Một đồ thị hai phía ngẫu nhiên có 12 đỉnh ở mỗi phần và 74 cạnh (hạt giống 1). (a) Hai đỉnh ngẫu nhiên của phần dưới, tô màu nhấn. (b) Lân cận chung $A$ của chúng, gồm 3 đỉnh ở trên kề với cả hai. Cỡ trung bình của $A$ là $3.74$, và cận của @sec:drch-opening là $3.17$.
:::

Chọn ngẫu nhiên vài đỉnh $T$ trong $Y$, và gọi $A$ là tập các đỉnh kề chung của chúng trong $X$. Một cặp có ít đỉnh kề chung khó nằm trong $A$, vì mọi đỉnh của $T$ đều phải rơi vào các đỉnh kề chung đó. Các đỉnh của $A$ không được chọn một cách độc lập, và đó là nguồn gốc tên gọi của phương pháp.

Chương này chứng minh bổ đề làm nền cho phương pháp và áp dụng nó vào số Turán, số Ramsey và phép chia nhỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- tính cận $d^t / n^{t-1} - \binom{n}{r} (m/n)^t$ của bổ đề, và chọn $t$ tốt nhất;
- chứng minh bổ đề lựa chọn ngẫu nhiên phụ thuộc bằng tính tuyến tính của kỳ vọng và bất đẳng thức Jensen;
- nhúng một đồ thị hai phía $H$ vào một tập $U$ trong đó mỗi $r$ đỉnh có ít nhất $\lvert V(H) \rvert$ đỉnh kề chung;
- chứng minh $\operatorname{ex}(n, H) = O(n^{2 - 1/r})$ khi mỗi đỉnh ở một phần của $H$ có bậc không quá $r$;
- chứng minh $r(H) \le \Delta \, 2^{\Delta + 3} \, n$ cho một đồ thị hai phía $H$ có $n$ đỉnh và bậc lớn nhất $\Delta$, và chặn số Ramsey của các hình lập phương;
- tìm phép chia nhỏ bậc 1 của $K_k$ với mỗi $k \le \varepsilon^{3/2} \sqrt{n}$ trong một đồ thị có $\varepsilon n^2$ cạnh;
- chạy phương pháp như một chương trình, và so sánh cỡ của tập nó tìm được với bổ đề.

## Kiến thức cần có

Từ D1 Chương 9, bạn cần [[neighbourhood|lân cận]], [[bipartite-graph|đồ thị hai phía]], [[complete-bipartite-graph|đồ thị hai phía đầy đủ]] (@def:graph-complete-bipartite) và [[hypercube-graph|đồ thị siêu lập phương]] $Q_d$ (@def:graph-hypercube). Từ D1 Chương 14, bạn cần [[ramsey-number|các số Ramsey]] (@def:ramsey-number). Từ D3 Chương 8, bạn cần [[extremal-number|số cực trị]] (@def:tur-extremal-number) và cận của Kővári, Sós và Turán (@thm:tur-kst). D3 Chương 5 định nghĩa [[degenerate-graph|đồ thị suy biến]] (@def:vcol-degenerate), và D3 Chương 12 định nghĩa [[graph-subdivision|phép chia nhỏ]] (@def:kur-subdivision). Từ P1, bạn cần bất đẳng thức Jensen cho hàm [[convex-function|lồi]] (@thm:jensen). Bạn cần tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite) từ D1 Chương 15, và từ Chương 2 là [[deletion-method|phương pháp xóa]] (@thm:altr-independent).
