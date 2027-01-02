---
title: "Ghi chú"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/notes.md
source_hash: "532752c8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Weyl tìm ra công thức đặc trưng của ông năm 1925, cho các nhóm Lie nửa đơn compact, bằng tích phân trên nhóm [@weyl1925]. Năm 1971 Bernstein, Gelfand và Gelfand đưa ra một chứng minh đại số bằng các môđun Verma [@bernstein1971]. Chứng minh của ta cho @thm:wkch-character-formula đi theo cùng con đường đó: toán tử Casimir hạn chế các nhân tử, và tính phản đối xứng làm nốt phần còn lại. Năm 1974 Kac phát biểu công thức cho các đại số Kac-Moody đối xứng hóa được, và ông nhận thấy rằng với các đại số afin, đồng nhất thức mẫu thức cho các đồng nhất thức Macdonald [@kac1974]. Năm 1976 Garland và Lepowsky tính đồng điều của $\mathfrak{n}_-$ với hệ số trong $L(\Lambda)$, và nhờ đó đưa ra một chứng minh thứ hai [@garlandlepowsky1976]; @exr:wkch-garland-lepowsky phác thảo chứng minh này. Năm 1981 Gabber và Kac chứng minh rằng các hệ thức Serre xác định $\mathfrak{g}(A)$ với $A$ đối xứng hóa được [@gabberkac1981]. Kumar năm 1987 và Mathieu năm 1988 chứng minh công thức với mọi ma trận Cartan suy rộng, với đại số $\mathfrak{g}^1$ và các môđun $L^{\max}(\Lambda)$ [@kumar1987; @mathieu1988]. @sec:wkch-next trình bày tình trạng của hai câu hỏi mà kết quả này để lại.

## Đi tiếp từ đây

@sec:wkch-next nói Chương 8 làm gì với công thức. Chương 10 viết các đặc trưng của các đại số afin bằng các hàm theta, và Chương 11 dựng $L(\Lambda_0)$ bằng các toán tử đỉnh. Mục cuối của Chương 11 phát biểu cách dựng chính của Lepowsky và Wilson, trên một không gian các đa thức có số chiều phân bậc là @eq:wkch-odd-parts.

Trong Mathlib [@mathlib2026], `CoxeterSystem.lengthParity` là đồng cấu từ một nhóm Coxeter vào $\mathbb{Z}/2$ cho bởi tính chẵn lẻ của độ dài; nó là dấu $\varepsilon$ của @lem:wkch-sign. `HahnSeries` cho các tổng hình thức có giá được sắp thứ tự tốt, gần với vành $\mathcal{E}$. Mathlib không có công thức đặc trưng Weyl. @exr:wkch-lean-two-generators kiểm tra một đồng nhất thức cắt cụt bằng `ring`.

## Sách khác

[@kac1990, Chapter 10] chứng minh công thức đặc trưng của chương này, và định lý Gabber-Kac là [@kac1990, Theorem 9.11]. [@carter2005, Chapter 19] viết về các biểu diễn của các đại số đối xứng hóa được. Với một đại số Lie đơn, cùng chứng minh này có trong A9 Chương 12.

## Cùng trao đổi

1. Bước nào của chứng minh @thm:wkch-character-formula không đứng vững với một ma trận không đối xứng hóa được, và bước nào vẫn dùng được?
2. Công thức cho môđun tầm thường là một đồng nhất thức giữa các tổng hình thức. Vì sao kiểm tra nó tại hữu hạn điểm là chưa đủ, trong khi với một đa thức thì làm như vậy là đủ?
3. @prop:wkch-relations cần công thức đặc trưng, dù phát biểu của nó không nói gì về đặc trưng. Hãy giải thích cho một người bạn vì sao.
4. Sự chuyên biệt hóa chính của $L(\Lambda)$ là một tích trên các nghiệm của $\mathfrak{g}(A^T)$, không phải của $\mathfrak{g}(A)$. Tìm một ma trận $A$ sao cho hai hệ nghiệm khác nhau, và so sánh hai tích đến $q^6$.
5. Dự án nhỏ: dùng chương trình `examples/A20/character` để tính các bội của nghiệm với $a_{12} = a_{21} = -5$ đến chiều cao $10$, và so sánh chúng với số chiều của đại số Lie tự do trên hai phần tử sinh.
