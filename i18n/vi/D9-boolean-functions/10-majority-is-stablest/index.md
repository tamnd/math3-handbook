---
title: "Hàm đa số là ổn định nhất"
source: content/D9-boolean-functions/10-majority-is-stablest/index.md
source_hash: "5c815ea3"
translator: agent
reviewed_by: ""
---

Trong các hàm Boole cân bằng không có tọa độ nào có độ ảnh hưởng lớn, hàm nào thay đổi ít nhất dưới tác động của nhiễu? Chương này chứng minh rằng đó là hàm đa số. Cho $f \colon \{-1, 1\}^n \to [0, 1]$ có trung bình $\mu$ và có mọi độ ảnh hưởng không quá $\varepsilon \le e^{-e}$, và cho $0 \le \rho < 1$. Khi đó
$$ \operatorname{Stab}_\rho[f] \le \Lambda_\rho(\mu, \mu) + \Big( 9 + \frac{3}{1 - \rho} \Big) \frac{\ln \ln(1/\varepsilon)}{\ln(1/\varepsilon)} , $$
trong đó $\Lambda_\rho(\mu, \mu)$ là độ ổn định của một nửa không gian có độ đo $\mu$ trong không gian Gauss. Chứng minh chuyển sang không gian Gauss bằng nguyên lý bất biến của Chương 9, và ở đó nó dùng định lý Borell: các nửa không gian là những tập ổn định nhất. Sau đó chương áp dụng kết quả này cho các cuộc bầu cử, cho bài toán lát cắt cực đại và cho bất đẳng thức đẳng chu Gauss. @fig:mjst-table so sánh ba quy tắc bỏ phiếu cho $15$ người bỏ phiếu với giới hạn $\frac{2}{\pi} \arcsin \rho$ của hàm đa số.

::: figure fig:mjst-table {fig=d9-mjst-table width=0.6}
Độ ổn định với nhiễu $\operatorname{Stab}_\rho$ của ba quy tắc cân bằng cho $15$ người bỏ phiếu: hàm độc tài, nửa không gian với $w = 5$ và $\mathrm{Maj}_{15}$. Đường cong nét đứt là $\frac{2}{\pi} \arcsin \rho$, giới hạn của hàm đa số. Đường chấm chấm đánh dấu $\rho = \frac12$, giá trị dùng trong bảng của @sec:mjst-opening. Vòng $\mathrm{Maj}_3$ trong bảng đó cách $\mathrm{Maj}_{15}$ không quá $0.026$ và không được vẽ.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính và ước lượng hàm góc phần tư $\Lambda_\rho$, tức độ ổn định với nhiễu Gauss của một nửa không gian;
- chứng minh định lý Borell bằng nửa nhóm nhiễu, và chỉ ra dấu của $\rho$ có vai trò ở bước nào;
- chứng minh định lý “hàm đa số là ổn định nhất” (majority is stablest) với các hằng số tường minh, cả cho các độ ảnh hưởng bậc thấp và cho $\rho < 0$;
- suy ra cận $0.91226$ cho các kết quả hợp lý, phép thử lát cắt và số $0.87857$ của nó, và bất đẳng thức đẳng chu Gauss;
- phân biệt kết quả nào đã được chứng minh, kết quả nào chỉ được phát biểu, và kết quả nào dựa trên một giả thuyết.

## Kiến thức cần có

Từ cuốn sách này, bạn cần:

- đẳng thức Parseval (@thm:wcub-parseval) và [[influence-of-coordinate|các độ ảnh hưởng]] (@def:infl-influence, @prop:infl-fourier);
- [[noise-stability|độ ổn định với nhiễu]], [[noise-operator|toán tử nhiễu]] và công thức Sheppard (@prop:nstb-stability, @lem:nstb-sheppard, @thm:nstb-majority, @thm:nstb-kalai);
- toán tử nhiễu Gauss và khai triển Hermite (@prop:gsip-noise, @prop:gsip-eigen) và @prop:gsip-bounded.

Về xác suất, bạn cần:

- các [[gaussian-random-vector|vectơ Gauss]] và [[bivariate-normal-distribution|phân phối chuẩn hai chiều]] (@prop:lind-gaussian-linear, @prop:jd-bivariate-normal).

Về lý thuyết độ đo, bạn cần:

- các định lý Fubini và Tonelli, định lý hội tụ bị trội và phép lấy đạo hàm dưới dấu tích phân (@thm:fub-fubini, @thm:mct-dominated, @thm:mct-parameter-derivative).
