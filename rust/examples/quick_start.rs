use crawlora_metacritic::{Client, MetacriticBrowseParams, ModelMetacriticBrowseResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .metacritic
        .browse(MetacriticBrowseParams {
            type_: Some("game".to_owned()),
            per_page: Some(5),
            ..Default::default()
        })
        .await?;
    let data: ModelMetacriticBrowseResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
