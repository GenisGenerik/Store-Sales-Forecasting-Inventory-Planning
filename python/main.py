
import pandas as pd

from analysis.sales import SalesAnalysis
from cleaning.sales import SalesCleaning
from extractor import DataExtractor
from model.sales import BaselineModel, SalesModel
from storage.sales import SalesStorage
from transform.sales import SalesTransform


def tampilkan_metrik(judul: str, metrik: dict[str, float]) -> None:
    print(f"\n=== {judul} ===")
    print(f"MAE  : {metrik['MAE']:.4f}")
    print(f"RMSE : {metrik['RMSE']:.4f}")


def tampilkan_hasil(
    analisis: SalesAnalysis,
    hasil: pd.DataFrame,
    hasil_baseline: pd.DataFrame,
) -> None:
    metrik_model = analisis.evaluate_metrics(hasil)
    metrik_baseline = analisis.evaluate_metrics(hasil_baseline)

    tampilkan_metrik("Evaluasi Model", metrik_model)
    tampilkan_metrik("Evaluasi Baseline", metrik_baseline)

    per_kategori = analisis.analyze_by_family(hasil)
    per_toko = analisis.analyze_by_store(hasil)

    print("\nKesalahan Prediksi per Kategori")
    print(per_kategori.to_string(index=False))

    print("\nKesalahan Prediksi per Toko")
    print(per_toko.to_string(index=False))


def run_pipeline() -> pd.DataFrame:
    extractor = DataExtractor()
    cleaner = SalesCleaning()
    transformer = SalesTransform()
    model = SalesModel()
    baseline = BaselineModel()
    storage = SalesStorage()
    analisis = SalesAnalysis()

    data = extractor.extract_sales()
    data = cleaner.clean(data)

    data = transformer.build_features(data)
    data_latih, data_uji = transformer.split_by_date(data)

    data_latih = cleaner.drop_missing_lags(data_latih)
    data_uji = cleaner.drop_missing_lags(data_uji)

    X_latih, y_latih = transformer.split_xy(data_latih)
    X_uji, y_uji = transformer.split_xy(data_uji)

    baseline.train(X_latih, y_latih)
    prediksi_baseline = baseline.predict(X_uji)

    hasil_baseline = pd.DataFrame({
        "actual_sales": y_uji.to_numpy(),
        "predicted_sales": prediksi_baseline,
    })

    model.train(X_latih, y_latih)
    prediksi = model.predict(X_uji)

    hasil = storage.save_results(
        data_uji,
        prediksi,
        "output/hasil_forecasting.csv",
        table_name="hasil_forecasting",
        if_exists="replace",
    )

    tampilkan_hasil(analisis, hasil, hasil_baseline)

    return hasil


if __name__ == "__main__":
    run_pipeline()
