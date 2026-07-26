const WebSocket = require('ws');
const http = require('http');

const server = http.createServer();
const wss = new WebSocket.Server({ server });

const players = new Map();

wss.on('connection', (ws) => {
    const playerId = Math.random().toString(36).substr(2, 9);
    
    ws.on('message', (message) => {
        try {
            const data = JSON.parse(message);
            
            switch(data.type) {
                case 'playerJoined':
                    players.set(playerId, {
                        id: playerId,
                        position: data.position
                    });
                    
                    // Broadcast to all clients
                    broadcast({
                        type: 'playerJoined',
                        playerId: playerId,
                        position: data.position
                    });
                    break;
                    
                case 'playerUpdate':
                    if (players.has(playerId)) {
                        const player = players.get(playerId);
                        player.position = data.position;
                        player.rotation = data.rotation;
                        player.stats = data.stats;
                        
                        // Broadcast to others
                        broadcastExcept(playerId, {
                            type: 'playerUpdate',
                            playerId: playerId,
                            ...data
                        });
                    }
                    break;
                    
                case 'chat':
                    broadcast({
                        type: 'chat',
                        playerId: playerId,
                        message: data.message
                    });
                    break;
            }
        } catch (error) {
            console.error('Error handling message:', error);
        }
    });
    
    ws.on('close', () => {
        players.delete(playerId);
        broadcast({
            type: 'playerLeft',
            playerId: playerId
        });
    });
});

function broadcast(data) {
    wss.clients.forEach((client) => {
        if (client.readyState === WebSocket.OPEN) {
            client.send(JSON.stringify(data));
        }
    });
}

function broadcastExcept(playerId, data) {
    wss.clients.forEach((client) => {
        if (client.readyState === WebSocket.OPEN) {
            client.send(JSON.stringify(data));
        }
    });
}

const PORT = process.env.PORT || 8080;
server.listen(PORT, () => {
    console.log(`Black Shadow server running on port ${PORT}`);
});
